"""Decide whether a serving change costs more accuracy than an agreed margin.

Items are paired: loss = baseline score - candidate score, in [-1, 1]. Two bets run side by side:

* PASS evidence bets against "the true loss is at least the margin".
* FAIL evidence bets against "the true loss is at most the margin".

Under its null each bet is a nonnegative supermartingale starting at 1, so by Ville's inequality it reaches 2/alpha
with probability at most alpha/2 however often it is checked. If neither does by the last planned item, one paired test
at level alpha/2 decides. Together each kind of wrong verdict stays within alpha: exactly for early stops, and by a
large-sample approximation for the last test. Items must be in random order, independent of each other
(no reworded copies of one question), and their number fixed in advance.
"""

from dataclasses import dataclass

import numpy as np
from scipy import stats

BETS = np.linspace(0.05, 0.95, 19)  # fractions of the largest bet that keeps wealth positive


@dataclass(frozen=True)
class Decision:
    verdict: str  # PASS, FAIL or UNDECIDED
    items_used: int
    observed_loss: float  # over the items used
    pass_evidence: float  # wealth at the stopping point; 2/alpha is needed
    fail_evidence: float
    final_z: float | None  # last paired test, positive towards PASS; None if it was not needed or not all items are in


def wealth(payoff: np.ndarray, largest_loss: float, alpha: float, planned: int) -> np.ndarray:
    """Wealth after each item. largest_loss is the worst possible payoff, as > 0.

    Half the money is spread over the fixed grid, which settles clear cases early. The other half makes one bet sized to
    reach 1/alpha by the last planned item, which is what a loss just past the margin needs. That bet uses the variance of
    earlier items only, so it stays fair, but the number of items must be chosen before looking at results.
    """
    seen = np.arange(1, len(payoff) + 1) + 1  # one made-up item with variance 1/4 steadies the start
    variance = (np.cumsum(payoff**2) + 0.25) / seen - (np.cumsum(payoff) / seen) ** 2
    variance = np.concatenate([[0.25], variance[:-1]])
    sized = np.minimum(np.sqrt(2 * np.log(1 / alpha) / (planned * variance)), BETS[-1] / largest_loss)
    logs = np.cumsum(np.log1p(np.vstack([np.outer(BETS / largest_loss, payoff), sized * payoff])), axis=1)
    shares = np.append(np.full(len(BETS), 0.5 / len(BETS)), 0.5)
    peak = logs.max(axis=0)
    return np.exp(np.minimum(peak, 700)) * (shares @ np.exp(logs - peak))


def decide(
    baseline: np.ndarray, candidate: np.ndarray, margin: float, alpha: float = 0.05, planned: int | None = None
) -> Decision:
    """Walk through paired scores in order and stop at the first decisive item.

    To check while answers still arrive, pass the first items of one fixed order and the same planned total every time.
    """
    baseline, candidate = np.asarray(baseline, float), np.asarray(candidate, float)
    if baseline.shape != candidate.shape or baseline.ndim != 1 or not len(baseline):
        raise ValueError("baseline and candidate must be non-empty 1-D arrays of equal length")
    if not (0 < margin < 1 and 0 < alpha < 1):
        raise ValueError("margin and alpha must be between 0 and 1")
    planned = len(baseline) if planned is None else planned
    if planned < len(baseline):
        raise ValueError("more items than planned")
    scores = np.concatenate([baseline, candidate])
    if not (np.isfinite(scores).all() and scores.min() >= 0 and scores.max() <= 1):
        raise ValueError("scores must be between 0 and 1")
    loss = baseline - candidate
    passing = wealth(margin - loss, 1 - margin, alpha / 2, planned)
    failing = wealth(loss - margin, 1 + margin, alpha / 2, planned)
    decisive = np.flatnonzero((passing >= 2 / alpha) | (failing >= 2 / alpha))
    stop = int(decisive[0]) if len(decisive) else len(loss) - 1
    verdict, final_z = "UNDECIDED", None
    if len(decisive):
        verdict = "PASS" if passing[stop] >= failing[stop] else "FAIL"
    elif len(loss) == planned:
        final_z = final_test(loss, margin)
        if abs(final_z) >= stats.norm.ppf(1 - alpha / 2):
            verdict = "PASS" if final_z > 0 else "FAIL"
    observed = float(loss[: stop + 1].mean())
    return Decision(verdict, stop + 1, observed, float(passing[stop]), float(failing[stop]), final_z)


def final_test(loss: np.ndarray, margin: float) -> float:
    """Paired z statistic, positive when the loss is below the margin.

    The variance assumes the loss sits at the margin. The usual one is near zero when few grades differ, which would
    pass small samples far too easily. For the same reason one whole grade is held back from the gap (a continuity
    correction).
    """
    variance = max((loss**2).mean(), abs(margin), 1 / len(loss)) - margin**2
    gap = margin - loss.mean()
    gap = np.sign(gap) * max(abs(gap) - 1 / len(loss), 0)
    return float(gap / np.sqrt(variance / len(loss)))


def loss_range(loss: np.ndarray, margin: float, alpha: float, planned: int, step: float = 0.002) -> tuple[float, float]:
    """Lowest and highest true loss that the items so far do not rule out, each wrong with probability at most alpha.

    Repeats the gate's own tests at other margins, so it stays valid however many items are in, before or after a verdict. Scanning inwards from
    both ends and rounding outwards needs no assumption that the tests agree from one margin to the next.
    """

    critical = stats.norm.ppf(1 - alpha / 2)

    def ruled_out(limit: float, side: int) -> bool:
        """side 1: the loss is below limit. side -1: it is above."""
        if wealth(side * (limit - loss), 1 - side * limit, alpha / 2, planned).max() >= 2 / alpha:
            return True
        return len(loss) == planned and side * final_test(loss, limit) >= critical

    steps = np.arange(np.ceil((-1 - margin) / step), np.floor((1 - margin) / step) + 1)
    limits = margin + steps * step
    limits = limits[np.abs(limits) < 1 - step / 2]
    high = next((x for x in limits[::-1] if not ruled_out(x, 1)), limits[0])
    low = next((x for x in limits if not ruled_out(x, -1)), limits[-1])
    # a lucky start that later items contradict can cross the limits; swapping them only widens the range
    low, high = sorted((low - step, high + step))
    return float(max(low, -1)), float(min(high, 1))


@dataclass(frozen=True)
class Noise:
    runs: int
    items: int
    flip_rate: float  # chance that two reruns grade the same item differently
    accuracy_range: float  # highest minus lowest run accuracy
    shared_shift_p: float  # Cochran's Q: small means whole runs move together, not just single items


def rerun_noise(runs: np.ndarray) -> Noise:
    """Measure disagreement between reruns of one unchanged setup. runs has shape (runs, items) with 0/1 scores."""
    runs = np.asarray(runs, float)
    if runs.ndim != 2 or runs.shape[0] < 2 or not runs.shape[1] or not np.isin(runs, (0, 1)).all():
        raise ValueError("need at least two runs of 0/1 scores")
    k, n = runs.shape
    right = runs.sum(axis=0)
    flip_rate = float((2 * right * (k - right)).sum() / (k * (k - 1) * n))
    spread = (right * (k - right)).sum()
    totals = runs.sum(axis=1)
    q = k * (k - 1) * ((totals - totals.mean()) ** 2).sum() / spread if spread else 0.0
    return Noise(k, n, flip_rate, float(np.ptp(totals) / n), float(stats.chi2.sf(q, k - 1)))


def verdict_rate(verdict: str, items: int, loss: float, margin: float, disagreement: float, alpha: float) -> float:
    """Simulated chance of a verdict when the true loss is `loss` and `disagreement` of the grades change."""
    rng = np.random.default_rng(0)
    hits = 0
    for _ in range(500):
        u = rng.random(items)
        worse, better = u < (disagreement + loss) / 2, u > 1 - (disagreement - loss) / 2
        hits += decide(worse, better, margin, alpha).verdict == verdict
    return hits / 500


def items_needed(
    margin: float, disagreement: float, alpha: float = 0.05, power: float = 0.8, expected_loss: float = 0.0
) -> int:
    """Roughly how many items let the gate pass a change whose true loss is expected_loss.

    Simulated, so expect an error of up to about 10%.
    """
    if not (0 < margin < 1 and 0 < disagreement <= 1 and 0 < alpha < 1 and 0 < power < 1):
        raise ValueError("margin, disagreement, alpha and power must be between 0 and 1")
    if not (0 <= expected_loss < margin and expected_loss <= disagreement):
        raise ValueError("expected loss must be at least 0, below the margin and at most the disagreement")

    def enough(n: int) -> bool:
        return verdict_rate("PASS", n, expected_loss, margin, disagreement, alpha) >= power

    # a fixed-size test needs fewer items than the gate, so start there
    z = stats.norm.ppf(1 - alpha) + stats.norm.ppf(power)
    low = high = max(1, int(z**2 * (disagreement - expected_loss**2) / (margin - expected_loss) ** 2))
    if low > 10_000:
        raise ValueError(f"needs more than {low} questions, too many to simulate")
    while not enough(high):
        low, high = high, 2 * high
    while high - low > max(1, high // 50):
        middle = (low + high) // 2
        low, high = (low, middle) if enough(middle) else (middle, high)
    return high
