import numpy as np
import pytest
from scipy import stats

from upgradegate.gate import BETS, decide, final_test, items_needed, loss_range, rerun_noise, wealth


def paired(rng, n, drop, disagreement):
    """Baseline and candidate grades with a given true drop and share of changed grades."""
    u = rng.random(n)
    worse, better = u < (disagreement + drop) / 2, (u >= (disagreement + drop) / 2) & (u < disagreement)
    same = rng.random(n) < 0.7
    return np.where(worse, 1, np.where(better, 0, same)), np.where(worse, 0, np.where(better, 1, same))


def test_wealth_matches_direct_products():
    payoff, largest = np.array([0.05, -0.95, 0.05, 1.05]), 0.95
    grid, sized, expected = np.ones(len(BETS)), 1.0, []
    for t, x in enumerate(payoff):
        past = payoff[:t]
        variance = ((past**2).sum() + 0.25) / (t + 1) - (past.sum() / (t + 1)) ** 2
        grid = grid * (1 + BETS / largest * x)
        sized *= 1 + min(np.sqrt(2 * np.log(20) / (4 * variance)), 0.95 / largest) * x
        expected.append((grid.mean() + sized) / 2)
    np.testing.assert_allclose(wealth(payoff, largest, 0.05, 4), expected)


def test_loss_just_past_the_margin_is_usually_found():
    # early stopping alone finds about 84% of these
    rng = np.random.default_rng(4)
    assert sum(decide(*paired(rng, 1300, 0.08, 0.12), margin=0.05).verdict == "FAIL" for _ in range(1000)) >= 865


def test_wrong_decisions_stay_within_alpha_at_the_margin():
    rng = np.random.default_rng(1)
    verdicts = [decide(*paired(rng, 1000, 0.05, 0.12), margin=0.05).verdict for _ in range(1000)]
    # 0.05 plus three standard errors
    assert verdicts.count("PASS") / 1000 <= 0.071
    assert verdicts.count("FAIL") / 1000 <= 0.071


@pytest.mark.parametrize("n", [20, 60, 100, 300])
@pytest.mark.parametrize("disagreement", [0.05, 0.06, 0.12, 0.3])
def test_final_test_is_within_its_half_of_alpha(n, disagreement):
    """Exact chance of a wrong verdict when the true loss equals the margin, summed over all possible outcomes."""
    worse, better = np.meshgrid(np.arange(n + 1), np.arange(n + 1), indexing="ij")
    possible = worse + better <= n
    worse, better = worse[possible], better[possible]
    p = np.array([(disagreement + 0.05) / 2, (disagreement - 0.05) / 2, 1 - disagreement])
    chance = stats.multinomial.pmf(np.stack([worse, better, n - worse - better], axis=1), n, p)
    z = np.array([final_test(np.repeat([1.0, -1.0, 0.0], [w, b, n - w - b]), 0.05) for w, b in zip(worse, better)])
    assert chance[z >= 1.96].sum() <= 0.027 and chance[z <= -1.96].sum() <= 0.027


@pytest.mark.parametrize(("drop", "disagreement"), [(0.0, 0.02), (0.02, 0.1), (0.08, 0.12)])
def test_loss_range_holds_the_true_loss_when_the_gate_stops_early(drop, disagreement):
    rng = np.random.default_rng(7)
    too_low = too_high = 0
    for _ in range(100):
        baseline, candidate = paired(rng, 200, drop, disagreement)
        used = decide(baseline, candidate, 0.05).items_used
        low, high = loss_range((baseline * 1.0 - candidate)[:used], 0.05, 0.05, 200, step=0.02)
        too_high += low > drop
        too_low += high < drop
    # 0.05 plus three standard errors
    assert too_low <= 11 and too_high <= 11


def test_more_answers_narrow_the_loss_range():
    baseline, candidate = paired(np.random.default_rng(9), 800, 0.0, 0.06)
    loss, used = baseline * 1.0 - candidate, decide(baseline, candidate, 0.05).items_used
    early, finished = loss_range(loss[:used], 0.05, 0.05, 800), loss_range(loss, 0.05, 0.05, 800)
    assert used < 800
    assert early[0] < finished[0] < finished[1] < early[1] <= 0.05


def test_loss_range_is_never_inverted():
    # harmless at first, then much worse
    low, high = loss_range(np.repeat([0.0, 1.0], [300, 300]), 0.05, 0.05, 600)
    assert low < high


def test_loss_range_agrees_with_the_verdict():
    rng = np.random.default_rng(8)
    for drop in (0.0, 0.05, 0.12):
        baseline, candidate = paired(rng, 800, drop, 0.12)
        result = decide(baseline, candidate, 0.05)
        low, high = loss_range((baseline * 1.0 - candidate)[: result.items_used], 0.05, 0.05, 800)
        assert low < high
        assert result.verdict == ("PASS" if high <= 0.05 else "FAIL" if low >= 0.05 else "UNDECIDED")


def test_harmless_change_passes_and_large_drop_fails():
    rng = np.random.default_rng(2)
    assert sum(decide(*paired(rng, 1300, 0.0, 0.1), margin=0.05).verdict == "PASS" for _ in range(100)) >= 95
    assert sum(decide(*paired(rng, 1300, 0.12, 0.15), margin=0.05).verdict == "FAIL" for _ in range(100)) >= 95


def test_too_few_items_is_undecided():
    assert decide(np.ones(10), np.ones(10), margin=0.05).verdict == "UNDECIDED"


def test_long_streams_do_not_overflow():
    result = decide(np.ones(200_000), np.zeros(200_000), margin=0.05)
    assert result.verdict == "FAIL" and np.isfinite(wealth(np.full(200_000, 0.95), 0.95, 0.05, 200_000)).all()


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


@pytest.mark.parametrize("loss", [0.0, 0.02])
def test_planned_items_give_the_requested_power(loss):
    n = items_needed(0.05, 0.12, expected_loss=loss)
    rng = np.random.default_rng(5)
    passed = sum(decide(*paired(rng, n, loss, 0.12), margin=0.05).verdict == "PASS" for _ in range(1000)) / 1000
    assert 0.74 <= passed <= 0.86


def test_plan_refuses_sizes_it_cannot_simulate():
    with pytest.raises(ValueError, match="too many to simulate"):
        items_needed(0.01, 0.1, expected_loss=0.008)


def test_checking_while_answers_arrive_matches_the_full_run():
    rng = np.random.default_rng(6)
    for drop in (0.0, 0.05, 0.12):
        baseline, candidate = paired(rng, 600, drop, 0.12)
        full = decide(baseline, candidate, 0.05)
        for n in range(20, 601, 20):
            part = decide(baseline[:n], candidate[:n], 0.05, planned=600)
            if part.verdict != "UNDECIDED":
                break
        assert (part.verdict, part.items_used) == (full.verdict, full.items_used)
        assert part.pass_evidence == pytest.approx(full.pass_evidence)
