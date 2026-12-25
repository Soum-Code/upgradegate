"""Check four claims in the documents about the final gate by simulation. Writes results/checks.json.

Everywhere 12% of grades differ and the true loss sits exactly at the margin, unless a row says otherwise.
"""

import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy import stats

from upgradegate.gate import decide, final_test, loss_range, wealth

ALPHA, MARGIN, ITEMS, DISAGREEMENT = 0.05, 0.05, 1300, 0.12
REPEATS = 5000
GROWING_REPEATS = 2000  # each repeat runs the gate up to 26 times
SCANS = 5  # full range scans of each kind per coverage row; one takes up to a second
VERSIONS = 5
EXTENSION = 500  # questions at the start and in each extension


def losses(u: np.ndarray, drop: float = MARGIN, disagreement: float = DISAGREEMENT) -> np.ndarray:
    """Turn uniform draws into baseline grade minus candidate grade."""
    return np.where(u < (disagreement + drop) / 2, 1.0, np.where(u < disagreement, -1.0, 0.0))


def share(hits: int, repeats: int) -> dict:
    rate = hits / repeats
    return {"rate": round(rate, 4), "standard_error": round((rate * (1 - rate) / repeats) ** 0.5, 4)}


def coverage(rng: np.random.Generator, items: int, disagreement: float, drop: float) -> dict:
    """How often the range excludes the true loss, on each side.

    The range can only be wrong after its test at the true loss itself rules that loss out, at any look. Counting that
    covers stopping at any time and is far quicker than a full scan. A few repeats of each kind run the real scan.
    """
    critical = stats.norm.ppf(1 - ALPHA / 2)
    ruled_out, scanned, scan_wrong = {1: 0, -1: 0}, {True: 0, False: 0}, {True: 0, False: 0}
    for _ in range(REPEATS):
        loss = losses(rng.random(items), drop, disagreement)
        z = final_test(loss, drop)
        out = {
            side: bool(
                wealth(side * (drop - loss), 1 - side * drop, ALPHA / 2, items).max() >= 2 / ALPHA
                or side * z >= critical
            )
            for side in (1, -1)
        }
        for side, value in out.items():
            ruled_out[side] += value
        either = any(out.values())
        if scanned[either] < SCANS:
            low, high = loss_range(loss, MARGIN, ALPHA, items)
            scanned[either] += 1
            scan_wrong[either] += not low - 1e-9 <= drop <= high + 1e-9
    return {
        "upper_limit_wrong_at_most": share(ruled_out[1], REPEATS),
        "lower_limit_wrong_at_most": share(ruled_out[-1], REPEATS),
        "full_scans": {
            "true_loss_ruled_out": {"scans": scanned[True], "range_wrong": scan_wrong[True]},
            "true_loss_not_ruled_out": {"scans": scanned[False], "range_wrong": scan_wrong[False]},
        },
    }


def related(rng: np.random.Generator, copy_chance: float, averaged: bool) -> dict:
    """Wrong passes when each version copies its question's shared outcome with copy_chance, else draws its own.

    Two versions of one question then have correlation copy_chance squared.
    """
    hits = 0
    for _ in range(REPEATS):
        own = rng.random((ITEMS // VERSIONS, VERSIONS))
        shared = rng.random((ITEMS // VERSIONS, 1))
        loss = losses(np.where(rng.random(own.shape) < copy_chance, shared, own))
        worse, better = loss > 0, loss < 0
        if averaged:
            worse, better = worse.mean(axis=1), better.mean(axis=1)
        else:
            order = rng.permutation(ITEMS)
            worse, better = worse.ravel()[order], better.ravel()[order]
        hits += decide(worse, better, MARGIN, ALPHA).verdict == "PASS"
    return {"wrong_pass": share(hits, REPEATS)}


def gate(loss: np.ndarray) -> str:
    """The verdict of `upgradegate gate`, which shuffles the questions, so each length gives another order."""
    loss = loss[np.random.default_rng(0).permutation(len(loss))]
    return decide(loss > 0, loss < 0, MARGIN, ALPHA).verdict


def growing(rng: np.random.Generator, disagreement: float, right_plan: bool) -> dict:
    """Wrong verdicts when checking every 50 answers and stopping at the first PASS or FAIL.
    With the right planned number, one call on all answers stops where the repeated checks would.
    """
    sizes = (ITEMS,) if right_plan else range(50, ITEMS + 1, 50)
    hits = {"PASS": 0, "FAIL": 0, "UNDECIDED": 0}
    for _ in range(GROWING_REPEATS):
        loss = losses(rng.random(ITEMS), disagreement=disagreement)
        for n in sizes:
            verdict = gate(loss[:n])
            if verdict != "UNDECIDED":
                break
        hits[verdict] += 1
    return {"wrong_pass": share(hits["PASS"], GROWING_REPEATS), "wrong_fail": share(hits["FAIL"], GROWING_REPEATS)}


def extending(rng: np.random.Generator) -> dict:
    """Wrong passes when each UNDECIDED is answered by adding questions and running the gate again on all of them."""
    hits = [0, 0, 0]
    for _ in range(REPEATS):
        loss = losses(rng.random(3 * EXTENSION))
        for stage in range(3):
            n = (stage + 1) * EXTENSION
            verdict = gate(loss[:n])
            if verdict != "UNDECIDED":
                break
        for later in range(stage, 3):
            hits[later] += verdict == "PASS"
    return {f"wrong_pass_after_{k}_extensions": share(h, REPEATS) for k, h in enumerate(hits)}


CHECKS = {"coverage": coverage, "related": related, "growing": growing, "extending": extending}


def run(seed: int, name: str, setup: dict) -> dict:
    return CHECKS[name](np.random.default_rng([2, seed]), **setup)


def main() -> None:
    rows = []
    for disagreement in (0.06, 0.12, 0.2):
        for right_plan in (False, True):
            rows.append({"check": "growing", "setup": {"disagreement": disagreement, "right_plan": right_plan}})
    rows.append({"check": "extending", "setup": {}})
    for copy_chance in (0.0, 0.7, round(0.7**0.5, 4)):  # correlation 0, 0.49 and 0.7
        for averaged in (False, True):
            rows.append({"check": "related", "setup": {"copy_chance": copy_chance, "averaged": averaged}})
    for items in (100, 600):
        for disagreement in (0.06, 0.12, 0.2):
            for drop in (0.0, 0.05, 0.1):
                if drop <= disagreement:
                    setup = {"items": items, "disagreement": disagreement, "drop": drop}
                    rows.append({"check": "coverage", "setup": setup})
    names, setups = [r["check"] for r in rows], [r["setup"] for r in rows]
    with ProcessPoolExecutor(3) as pool:
        for row, result in zip(rows, pool.map(run, range(len(rows)), names, setups), strict=True):
            row["result"] = result
            print(row["check"], row["setup"], result, flush=True)
    settings = {
        "alpha": ALPHA,
        "margin": MARGIN,
        "items": ITEMS,
        "disagreement": DISAGREEMENT,
        "repeats": REPEATS,
        "growing_repeats": GROWING_REPEATS,
        "versions": VERSIONS,
        "extension": EXTENSION,
        "seed": 2,
    }
    out = Path("results/checks.json")
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps({"settings": settings, "rows": rows}, indent=1) + "\n")


if __name__ == "__main__":
    main()
