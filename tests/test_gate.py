import numpy as np
import pytest

from upgradegate.gate import BETS, decide, items_needed, rerun_noise, wealth


def paired(rng, n, drop, disagreement):
    """Baseline and candidate grades with a given true drop and share of changed grades."""
    u = rng.random(n)
    worse, better = u < (disagreement + drop) / 2, (u >= (disagreement + drop) / 2) & (u < disagreement)
    same = rng.random(n) < 0.7
    return np.where(worse, 1, np.where(better, 0, same)), np.where(worse, 0, np.where(better, 1, same))


def test_wealth_matches_direct_products():
    payoff = np.array([0.05, -0.95, 0.05, 1.05])
    direct = [np.mean([np.prod(1 + b / 0.95 * payoff[: t + 1]) for b in BETS]) for t in range(4)]
    np.testing.assert_allclose(wealth(payoff, 0.95), direct)


def test_wrong_decisions_stay_within_alpha_at_the_margin():
    rng = np.random.default_rng(1)
    verdicts = [decide(*paired(rng, 1000, 0.05, 0.12), margin=0.05).verdict for _ in range(1000)]
    # 0.05 plus three standard errors
    assert verdicts.count("PASS") / 1000 <= 0.071
    assert verdicts.count("FAIL") / 1000 <= 0.071


def test_harmless_change_passes_and_large_drop_fails():
    rng = np.random.default_rng(2)
    assert sum(decide(*paired(rng, 1300, 0.0, 0.1), margin=0.05).verdict == "PASS" for _ in range(100)) >= 95
    assert sum(decide(*paired(rng, 1300, 0.12, 0.15), margin=0.05).verdict == "FAIL" for _ in range(100)) >= 95


def test_too_few_items_is_undecided():
    assert decide(np.ones(10), np.ones(10), margin=0.05).verdict == "UNDECIDED"


def test_long_streams_do_not_overflow():
    result = decide(np.ones(200_000), np.zeros(200_000), margin=0.05)
    assert result.verdict == "FAIL" and np.isfinite(wealth(np.full(200_000, 0.95), 0.95)).all()


@pytest.mark.parametrize(
    ("baseline", "candidate", "margin"),
    [([1, 0], [1], 0.05), ([], [], 0.05), ([1], [1], 0.0), ([2], [1], 0.05), ([np.nan], [1], 0.05)],
)
def test_bad_input_is_rejected(baseline, candidate, margin):
    with pytest.raises(ValueError):
        decide(np.array(baseline), np.array(candidate), margin)


def test_noise_of_identical_runs_is_zero():
    noise = rerun_noise(np.tile([1, 0, 1, 1], (3, 1)))
    assert (noise.flip_rate, noise.accuracy_range, noise.shared_shift_p) == (0, 0, 1)


def test_noise_separates_item_flips_from_shared_shifts():
    rng = np.random.default_rng(3)
    base = rng.random(2000) < 0.7
    flips = np.array([base ^ (rng.random(2000) < 0.03) for _ in range(5)])
    assert rerun_noise(flips).shared_shift_p > 0.01
    flips[0, :200] = False
    assert rerun_noise(flips).shared_shift_p < 0.001


def test_flip_rate_by_hand():
    # the first item differs in 2 of the 3 run pairs, the second in none
    assert rerun_noise(np.array([[1, 1], [0, 1], [0, 1]])).flip_rate == pytest.approx(1 / 3)


def test_items_needed_by_hand():
    # (1.6449 + 0.8416)^2 * 0.1 / 0.03^2
    assert items_needed(0.03, 0.1) == 687
