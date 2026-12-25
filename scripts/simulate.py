"""Check error rates and item cost by simulation, against simpler gates. Writes results/simulation.json."""

import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy import stats

from upgradegate.gate import decide

ALPHA, MARGIN, ITEMS, REPEATS, LOOKS = 0.05, 0.05, 1300, 4000, 5


def boundary(rng: np.random.Generator, shape: float) -> np.ndarray:
    """One-sided z boundary at each of LOOKS equally spaced looks, calibrated on Brownian motion.

    shape 0.5 is O'Brien-Fleming, which stops late; 0 is Pocock, which stops early.
    """
    k = np.arange(1, LOOKS + 1)
    z = rng.standard_normal((400_000, LOOKS)).cumsum(axis=1) / np.sqrt(k)
    c = np.quantile((z * (k / LOOKS) ** shape).max(axis=1), 1 - ALPHA)
    return c * (LOOKS / k) ** shape


def z_scores(loss: np.ndarray, sizes: np.ndarray, plain: bool = False) -> np.ndarray:
    """Evidence that the loss is below the margin, at each sample size.

    Uses the same variance and one-grade correction as the gate's final test, unless plain asks for the textbook formula.
    """
    mean = loss.cumsum(axis=1)[:, sizes - 1] / sizes
    square = (loss**2).cumsum(axis=1)[:, sizes - 1] / sizes
    gap = MARGIN - mean
    if plain:
        return gap / np.sqrt(np.maximum(square - mean**2, 1e-12) / sizes)
    gap = np.sign(gap) * np.maximum(np.abs(gap) - 1 / sizes, 0)
    return gap / np.sqrt((np.maximum(square, MARGIN) - MARGIN**2) / sizes)


def first(hit_pass: np.ndarray, hit_fail: np.ndarray, sizes: np.ndarray) -> dict:
    """Outcome rates when stopping at the first look with a pass or fail."""
    hit = hit_pass | hit_fail
    at = np.where(hit.any(axis=1), hit.argmax(axis=1), len(sizes) - 1)
    row = np.arange(len(at))
    return {
        "pass": round(float(hit_pass[row, at].mean()), 4),
        "fail": round(float((hit_fail & ~hit_pass)[row, at].mean()), 4),
        "median_items": int(np.median(sizes[at])),
        "p90_items": int(np.quantile(sizes[at], 0.9)),
    }


def scenario(seed: int, row: dict, bounds: np.ndarray, pocock: np.ndarray) -> dict:
    """run_sd moves the true loss of a whole run, as a restart might. Items are dealt out evenly over the restarts."""
    rng = np.random.default_rng([1, seed])
    disagreement = row["disagreement"]
    runs = row["true_drop"] + row["run_sd"] * rng.standard_normal((REPEATS, row["restarts"]))
    shift = np.clip(runs, -disagreement, disagreement)[:, np.arange(ITEMS) % row["restarts"]]
    u = rng.random((REPEATS, ITEMS))
    worse = (disagreement + shift) / 2
    loss = np.where(u < worse, 1.0, np.where(u < disagreement, -1.0, 0.0))
    peeks = np.arange(50, ITEMS + 1, 10)
    looks = np.ceil(np.arange(1, LOOKS + 1) * ITEMS / LOOKS).astype(int)
    ours = [decide(x > 0, x < 0, MARGIN, ALPHA) for x in loss]
    verdicts, used = np.array([d.verdict for d in ours]), np.array([d.items_used for d in ours])
    crit = stats.norm.ppf(1 - ALPHA)
    zp, zl, zf = z_scores(loss, peeks, plain=True), z_scores(loss, looks), z_scores(loss, np.array([ITEMS]))
    raw = MARGIN - loss.mean(axis=1, keepdims=True)
    return {
        "upgradegate": {
            "pass": round(float((verdicts == "PASS").mean()), 4),
            "fail": round(float((verdicts == "FAIL").mean()), 4),
            "median_items": int(np.median(used)),
            "p90_items": int(np.quantile(used, 0.9)),
        },
        "group_sequential": first(zl >= bounds, zl <= -bounds, looks),
        "pocock": first(zl >= pocock, zl <= -pocock, looks),
        "fixed_size": first(zf >= crit, zf <= -crit, np.array([ITEMS])),
        "repeated_peeking": first(zp >= crit, zp <= -crit, peeks),
        "raw_threshold": first(raw > 0, raw <= 0, np.array([ITEMS])),
    }


def main() -> None:
    bounds, pocock = (boundary(np.random.default_rng(0), shape) for shape in (0.5, 0))
    rows = []
    for disagreement in (0.06, 0.12, 0.2):
        for drop in (0.0, 0.05, 0.07, 0.08, 0.1):
            if drop <= disagreement:
                rows.append({"disagreement": disagreement, "true_drop": drop, "run_sd": 0.0, "restarts": 1})
    for run_sd in (0.01, 0.02):
        for restarts in (1, 5, 10):
            rows.append({"disagreement": 0.12, "true_drop": 0.05, "run_sd": run_sd, "restarts": restarts})
    with ProcessPoolExecutor(6) as pool:
        results = list(pool.map(scenario, range(len(rows)), rows, [bounds] * len(rows), [pocock] * len(rows)))
    for row, gates in zip(rows, results, strict=True):
        print({k: v for k, v in row.items()})
        for name, g in gates.items():
            print(
                f"   {name:17} pass {g['pass']:.3f} fail {g['fail']:.3f} median {g['median_items']:5} p90 {g['p90_items']:5}"
            )
        row["gates"] = gates
    out = Path("results/simulation.json")
    out.parent.mkdir(exist_ok=True)
    settings = {"alpha": ALPHA, "margin": MARGIN, "max_items": ITEMS, "repeats": REPEATS, "seed": 0}
    out.write_text(json.dumps({"settings": settings, "rows": rows}, indent=1) + "\n")


if __name__ == "__main__":
    main()
