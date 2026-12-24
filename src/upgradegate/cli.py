"""Command line: `upgradegate gate`, `upgradegate noise` and `upgradegate plan`."""

import argparse
import json
import sys
from glob import glob
from pathlib import Path

import numpy as np

from upgradegate.gate import decide, items_needed, rerun_noise

EXIT = {"PASS": 0, "FAIL": 1, "UNDECIDED": 2}
BAD_INPUT = 3


def read_runs(paths: list[Path]) -> tuple[list[str], np.ndarray]:
    """Read JSONL files of {"id", "correct"} rows into sorted ids and a (runs, items) score matrix."""
    # PowerShell passes wildcards through unexpanded
    paths = [Path(match) for path in paths for match in sorted(glob(str(path))) or [path]]
    runs = []
    for path in paths:
        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        scores = {str(r["id"]): float(r["correct"]) for r in rows}
        if len(scores) != len(rows) or not rows:
            raise ValueError(f"{path}: empty file or repeated item ids")
        runs.append(scores)
    ids = sorted(runs[0])
    for path, scores in zip(paths, runs, strict=True):
        if sorted(scores) != ids:
            raise ValueError(f"{path}: item ids differ from {paths[0]}")
    return ids, np.array([[scores[i] for i in ids] for scores in runs])


def deal(runs: np.ndarray, order: np.ndarray) -> np.ndarray:
    """Score the items in the given order, taking them from the runs in turn so no single run decides the result."""
    return runs[np.arange(len(order)) % len(runs), order]


def gate(args: argparse.Namespace) -> int:
    ids, baseline = read_runs(args.baseline)
    candidate_ids, candidate = read_runs(args.candidate)
    if ids != candidate_ids:
        raise ValueError("baseline and candidate must contain the same item ids")
    order = np.random.default_rng(args.seed).permutation(len(ids))
    result = decide(deal(baseline, order), deal(candidate, order), args.margin, args.alpha)
    print(f"{result.verdict} after {result.items_used} of {len(ids)} items")
    print(f"observed accuracy loss {result.observed_loss:+.1%}, allowed {args.margin:.1%}")
    print(f"evidence needed {1 / args.alpha:.0f}: pass {result.pass_evidence:.3g}, fail {result.fail_evidence:.3g}")
    if min(len(baseline), len(candidate)) == 1:
        print("warning: only one run of a setup, so noise shared by that whole run is not controlled")
    return EXIT[result.verdict]


def noise(args: argparse.Namespace) -> int:
    result = rerun_noise(read_runs(args.runs)[1])
    print(f"{result.runs} runs of {result.items} items")
    print(f"two reruns grade {result.flip_rate:.2%} of items differently")
    print(f"accuracy differs by up to {result.accuracy_range:.2%} between runs")
    shared = "yes" if result.shared_shift_p < 0.05 else "not detected"
    print(f"whole runs shift together: {shared} (Cochran's Q, p={result.shared_shift_p:.3g})")
    return 0


def plan(args: argparse.Namespace) -> int:
    print(items_needed(args.margin, args.disagreement, args.alpha, args.power))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="upgradegate", description=__doc__)
    commands = parser.add_subparsers(required=True)
    p = commands.add_parser("gate", help="exit 0 for PASS, 1 for FAIL, 2 for UNDECIDED, 3 for bad input")
    p.add_argument("--baseline", type=Path, nargs="+", required=True, help="JSONL, one file per run")
    p.add_argument("--candidate", type=Path, nargs="+", required=True, help="JSONL, one file per run")
    p.add_argument("--margin", type=float, required=True, help="largest acceptable accuracy loss, e.g. 0.05")
    p.add_argument("--alpha", type=float, default=0.05, help="chance of each kind of wrong decision")
    p.add_argument("--seed", type=int, default=0, help="item order; fix it before looking at results")
    p.set_defaults(run=gate)
    p = commands.add_parser("noise", help="compare reruns of one unchanged setup")
    p.add_argument("runs", type=Path, nargs="+")
    p.set_defaults(run=noise)
    p = commands.add_parser("plan", help="items a fixed-size test would need")
    p.add_argument("--margin", type=float, required=True)
    p.add_argument("--disagreement", type=float, required=True, help="share of items graded differently")
    p.add_argument("--alpha", type=float, default=0.05)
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
