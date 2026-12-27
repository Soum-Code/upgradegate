"""Command line: `upgradegate gate`, `order`, `noise` and `plan`."""

import argparse
import json
import re
import sys
from glob import glob
from pathlib import Path

import numpy as np
from scipy import stats

from upgradegate.gate import decide, items_needed, loss_range, rerun_noise, verdict_rate

EXIT = {"PASS": 0, "FAIL": 1, "UNDECIDED": 2}
BAD_INPUT = 3


def expand(paths: list[Path]) -> list[Path]:
    """Resolve wildcards and put the run files in number order."""
    # PowerShell passes wildcards through unexpanded; a file that exists is never a wildcard, even if named run[1].jsonl
    paths = [Path(match) for path in paths for match in ([] if path.exists() else sorted(glob(str(path)))) or [path]]
    # r2 before r10, because `order` numbers the runs; the shell may already have sorted them the other way
    paths.sort(key=lambda path: [int(x) if x.isdecimal() else x for x in re.split(r"([0-9]+)", str(path))])
    if len({path.resolve() for path in paths}) != len(paths):
        raise ValueError("the same run file is listed twice")
    return paths


def read_runs(paths: list[Path], planned: list[str] | None = None) -> tuple[list[str], np.ndarray]:
    """Read JSONL files of {"id", "correct"} rows into sorted ids and a (runs, items) score matrix.

    With planned ids, files may be unfinished and missing answers become NaN.
    """
    paths = expand(paths)
    runs = []
    for path in paths:
        # not splitlines(), which also splits at characters that JSON allows inside a text, such as U+2028
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").split("\n") if line.strip()]
        scores = {str(r["id"]): float(r["correct"]) for r in rows}
        if len(scores) != len(rows) or not rows:
            raise ValueError(f"{path}: empty file or repeated item ids")
        if not all(0 <= score <= 1 for score in scores.values()):
            raise ValueError(f"{path}: scores must be between 0 and 1")
        runs.append(scores)
    ids = planned or sorted(runs[0])
    for path, scores in zip(paths, runs, strict=True):
        if set(scores) - set(ids) or (planned is None and len(scores) != len(ids)):
            raise ValueError(f"{path}: item ids differ from {'the baseline' if planned else paths[0]}")
    return ids, np.array([[scores.get(i, np.nan) for i in ids] for scores in runs])


def deal(runs: np.ndarray, order: np.ndarray) -> np.ndarray:
    """Score the items in the given order, taking them from the runs in turn so no single run decides the result."""
    return runs[np.arange(len(order)) % len(runs), order]


def item_order(count: int, seed: int) -> np.ndarray:
    return np.random.default_rng(seed).permutation(count)


def gate(args: argparse.Namespace) -> int:
    if {p.resolve() for p in expand(args.baseline)} & {p.resolve() for p in expand(args.candidate)}:
        raise ValueError("the same file is given as baseline and candidate")
    ids, baseline = read_runs(args.baseline)
    candidate = read_runs(args.candidate, ids)[1]
    planned = len(ids)
    order = item_order(planned, args.seed)
    old, new = deal(baseline, order), deal(candidate, order)
    missing = np.flatnonzero(np.isnan(new))
    ready = int(missing[0]) if len(missing) else planned  # skipping a gap could hide failed or slow answers
    if not ready:
        raise ValueError(
            "the first question in test order has no answer; answer them as `upgradegate order` lists them"
        )
    old, new = old[:ready], new[:ready]
    result = decide(old, new, args.margin, args.alpha, planned)
    print(f"{result.verdict} after {result.items_used} of {planned} items")
    print(f"observed accuracy loss {result.observed_loss:+.1%}, allowed {args.margin:.1%}")
    if ready > result.items_used:
        print(f"loss over all {ready} usable items {(old - new).mean():+.1%} (not part of the verdict)")
    low, high = loss_range(old - new, args.margin, args.alpha, planned)
    print(f"true loss between {low:+.1%} and {high:+.1%} (each limit {1 - args.alpha:.0%} sure, from {ready} items)")
    print(f"evidence needed {2 / args.alpha:.0f}: pass {result.pass_evidence:.3g}, fail {result.fail_evidence:.3g}")
    if result.final_z is not None:
        needed = stats.norm.ppf(1 - args.alpha / 2)
        print(f"final paired test: z {result.final_z:+.2f}, PASS needs {needed:+.2f}, FAIL needs {-needed:+.2f}")
    if ready < planned:
        print(f"unfinished: answers are complete up to item {ready} of {planned} in test order; later ones are ignored")
    elif result.verdict == "UNDECIDED":
        print("adding questions and rerunning would raise the error rate; a retry needs new questions")
    if min(len(baseline), len(candidate)) == 1:
        print("warning: only one run of a setup, so noise shared by that whole run is not controlled")
    return EXIT[result.verdict]


def order(args: argparse.Namespace) -> int:
    ids = read_runs(args.baseline)[0]
    if args.runs < 1:
        raise ValueError("--runs must be at least 1")
    for place, item in enumerate(item_order(len(ids), args.seed)):
        print(json.dumps({"id": ids[item], "run": place % args.runs + 1}))
    return 0


def noise(args: argparse.Namespace) -> int:
    result = rerun_noise(read_runs(args.runs)[1])
    print(f"{result.runs} runs of {result.items} items")
    print(f"two reruns grade {result.flip_rate:.2%} of items differently")
    print(f"accuracy differs by up to {result.accuracy_range:.2%} between runs")
    shared = "yes" if result.shared_shift_p < 0.05 else "not detected"
    print(f"whole runs shift together: {shared} (Cochran's Q, p={result.shared_shift_p:.3g})")
    return 0


def plan(args: argparse.Namespace) -> int:
    items = items_needed(args.margin, args.disagreement, args.alpha, args.power, args.expected_loss)
    print(f"about {items} questions")
    print("true loss   PASS   FAIL")
    for loss in sorted({0, args.expected_loss, args.margin / 2, 1.5 * args.margin, 2 * args.margin}):
        # a loss cannot be larger than the share of changed grades
        setting = (items, loss, args.margin, min(max(args.disagreement, loss), 1), args.alpha)
        print(f"{loss:9.1%} {verdict_rate('PASS', *setting):6.0%} {verdict_rate('FAIL', *setting):6.0%}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="upgradegate", description=__doc__)
    commands = parser.add_subparsers(required=True)
    p = commands.add_parser("gate", help="exit 0 for PASS, 1 for FAIL, 2 for UNDECIDED, 3 for bad input")
    p.add_argument("--baseline", type=Path, nargs="+", required=True, help="JSONL, one file per run")
    p.add_argument(
        "--candidate", type=Path, nargs="+", required=True, help="JSONL, one file per run; may be unfinished"
    )
    p.add_argument("--margin", type=float, required=True, help="largest acceptable accuracy loss, e.g. 0.05")
    p.add_argument("--alpha", type=float, default=0.05, help="chance of each kind of wrong decision")
    p.add_argument("--seed", type=int, default=0, help="item order; fix it before looking at results")
    p.set_defaults(run=gate)
    p = commands.add_parser("order", help="list the questions in test order, to stop a candidate run early")
    p.add_argument("--baseline", type=Path, nargs="+", required=True, help="the files you will give to gate")
    p.add_argument("--runs", type=int, default=1, help="number of candidate runs; run N is the Nth file by name")
    p.add_argument("--seed", type=int, default=0, help="the seed you will give to gate")
    p.set_defaults(run=order)
    p = commands.add_parser("noise", help="compare reruns of one unchanged setup")
    p.add_argument("runs", type=Path, nargs="+")
    p.set_defaults(run=noise)
    p = commands.add_parser("plan", help="roughly how many items the gate needs to pass an acceptable change")
    p.add_argument("--margin", type=float, required=True)
    p.add_argument("--disagreement", type=float, required=True, help="share of items graded differently")
    p.add_argument("--alpha", type=float, default=0.05)
    p.add_argument("--expected-loss", type=float, default=0.0, help="true loss that should still pass, e.g. 0.02")
    p.add_argument("--power", type=float, default=0.8)
    p.set_defaults(run=plan)
    try:
        args = parser.parse_args(argv)
    except SystemExit as stop:  # argparse exits with 2, which means UNDECIDED here
        return BAD_INPUT if stop.code else 0
    try:
        return args.run(args)
    except (ValueError, KeyError, TypeError, ArithmeticError, OSError) as error:
        print(f"error: {error!r}", file=sys.stderr)
        return BAD_INPUT


if __name__ == "__main__":
    sys.exit(main())
