"""Compare every setup with the baseline as docs/protocol.md describes: python scripts/analyse.py [data folder]

Reads <setup>__<task>__<run>.jsonl files. Writes results/benchmark.json and .md, or results/benchmark-<folder>.* for
any folder other than data/.
"""

import json
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict
from pathlib import Path

import numpy as np
from scipy import stats
from simulate import LOOKS, obrien_fleming, z_scores

from upgradegate.cli import deal, read_runs
from upgradegate.gate import decide, rerun_noise

BASELINE, MARGIN, ALPHA, ORDERS = "vllm-fp16", 0.05, 0.05, 1000


def other_gates(loss: np.ndarray, bounds: np.ndarray) -> dict[str, tuple[str, int]]:
    """Verdict and items used for the group-sequential and fixed-size tests on one ordering."""
    n = len(loss)
    looks = np.ceil(np.arange(1, LOOKS + 1) * n / LOOKS).astype(int)
    z = z_scores(loss[None], looks)[0]
    result = {"group_sequential": ("UNDECIDED", n)}
    for value, bound, size in zip(z, bounds, looks, strict=True):
        if abs(value) >= bound:
            result["group_sequential"] = ("PASS" if value > 0 else "FAIL", int(size))
            break
    final, critical = z[-1], stats.norm.ppf(1 - ALPHA)
    result["fixed_size"] = ("PASS" if final >= critical else "FAIL" if final <= -critical else "UNDECIDED", n)
    return result


def compare(job: tuple[str, str, np.ndarray, np.ndarray, np.ndarray]) -> dict:
    setup, task, baseline, candidate, bounds = job
    n = baseline.shape[1]
    change = candidate.mean(axis=0) - baseline.mean(axis=0)
    rng = np.random.default_rng(0)
    means = [change[rng.integers(0, n, n)].mean() for _ in range(4000)]
    order = np.random.default_rng(0).permutation(n)
    main = decide(deal(baseline, order), deal(candidate, order), MARGIN, ALPHA)
    counts: dict = defaultdict(lambda: defaultdict(list))
    for seed in range(ORDERS):
        order = np.random.default_rng([2, seed]).permutation(n)
        b, c = deal(baseline, order), deal(candidate, order)
        ours = decide(b, c, MARGIN, ALPHA)
        for gate, (verdict, used) in {
            "upgradegate": (ours.verdict, ours.items_used),
            **other_gates(b - c, bounds),
        }.items():
            counts[gate][verdict].append(used)
    gates = {}
    for gate, verdicts in counts.items():
        used = np.concatenate(list(verdicts.values()))
        gates[gate] = {v: len(verdicts.get(v, [])) / ORDERS for v in ("PASS", "FAIL", "UNDECIDED")}
        gates[gate]["median_items"] = int(np.median(used))
    return {
        "setup": setup,
        "task": task,
        "items": n,
        "runs": len(candidate),
        "accuracy": float(candidate.mean()),
        "baseline_accuracy": float(baseline.mean()),
        "change": float(change.mean()),
        "change_95": [float(x) for x in np.quantile(means, [0.025, 0.975])],
        "grades_changed": float((deal(baseline, np.arange(n)) != deal(candidate, np.arange(n))).mean()),
        "gate": asdict(main),
        "over_orders": gates,
        "rerun_noise": asdict(rerun_noise(candidate)) if len(candidate) > 1 else None,
    }


def table(rows: list[dict]) -> str:
    out = [
        (
            "| Task | Setup | Accuracy | Change (95% interval) | Verdict | Items used | Same verdict over 1,000 orders "
            "| Group-sequential: verdict, median items | Rerun flips |"
        ),
        "|---|---|---:|---:|---|---:|---:|---|---:|",
    ]
    for r in rows:
        g, s = r["gate"], r["over_orders"]["group_sequential"]
        usual = max(("PASS", "FAIL", "UNDECIDED"), key=s.get)
        low, high = r["change_95"]
        noise = f"{r['rerun_noise']['flip_rate']:.2%}" if r["rerun_noise"] else "one run"
        out.append(
            f"| {r['task']} | {r['setup']} | {r['accuracy']:.1%} | {100 * r['change']:+.1f} ({100 * low:+.1f} to "
            f"{100 * high:+.1f}) | {g['verdict']} | {g['items_used']} of {r['items']} "
            f"| {r['over_orders']['upgradegate'][g['verdict']]:.1%} | {usual} {s[usual]:.0%}, {s['median_items']} "
            f"| {noise} |"
        )
    return "\n".join(out) + "\n"


def main() -> None:
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "data")
    files = defaultdict(list)
    for path in sorted(folder.glob("*__*__*.jsonl")):
        setup, task, _ = path.stem.split("__")
        files[task, setup].append(path)
    bounds = obrien_fleming(np.random.default_rng(0))
    jobs, baselines = [], []
    for (task, setup), paths in sorted(files.items()):
        ids, scores = read_runs(paths)
        base_ids, base = read_runs(files[task, BASELINE])
        if ids != base_ids:
            raise ValueError(f"{setup} {task}: items differ from the baseline")
        if setup == BASELINE:
            accuracy = [round(float(x), 4) for x in scores.mean(axis=1)]
            baselines.append({"task": task, "run_accuracy": accuracy, "rerun_noise": asdict(rerun_noise(scores))})
        else:
            jobs.append((setup, task, base, scores, bounds))
    with ProcessPoolExecutor(6) as pool:
        rows = list(pool.map(compare, jobs))
    settings = {"baseline": BASELINE, "margin": MARGIN, "alpha": ALPHA, "orders": ORDERS}
    name = "benchmark" if folder.name == "data" else f"benchmark-{folder.name}"
    report = {"settings": settings, "baseline": baselines, "comparisons": rows}
    Path("results", f"{name}.json").write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")
    Path("results", f"{name}.md").write_text(table(rows), encoding="utf-8")
    print(json.dumps(baselines, indent=1))
    print(table(rows))


if __name__ == "__main__":
    main()
