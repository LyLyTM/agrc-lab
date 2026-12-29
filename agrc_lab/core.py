"""Exact-arithmetic census of the A-GRC abstract (arXiv:2612.44889).

Only numbers printed in the abstract are treated as data. Everything
derived is labelled as a bound, an implication, or a toy model.
Standard library only.
"""
from fractions import Fraction
import math
from statistics import NormalDist

# --- Abstract data (submitted 2026-12-28) -------------------------------
INSTANCES = 3388                 # ScreenSpot-Pro + MMBench-GUI L2-Advanced
QWEN_SCREENSPOT_GAIN_PP = Fraction(955, 100)    # over Direct
QWEN_POOLED_AGRC = Fraction(7181, 100)          # percent
QWEN_POOLED_BAMI = Fraction(7155, 100)
TOKEN_CUT_A = Fraction(424, 1000)               # one benchmark
TOKEN_CUT_B = Fraction(454, 1000)               # the other benchmark
DS_SCREENSPOT_GAIN_PP = Fraction(2366, 100)      # DeepSeek-V4.1-Flash
DS_AGRC = Fraction(5775, 100)                   # percent, ScreenSpot-Pro
DS_BAMI = Fraction(5825, 100)
DS_P_VALUE = 0.580
DS_CALL_CUT = Fraction(423, 1000)               # fewer visual API calls


def counts_matching_percent(percent, n):
    """All k in [0, n] whose k/n*100 rounds (2 dp) to `percent`."""
    target = float(percent)
    return [k for k in range(n + 1) if round(k / n * 100, 2) == target]


def pooled_counts():
    """(A-GRC correct, BAMI correct) implied by the pooled percents."""
    a = counts_matching_percent(QWEN_POOLED_AGRC, INSTANCES)
    b = counts_matching_percent(QWEN_POOLED_BAMI, INSTANCES)
    return a, b


def net_instances():
    a, b = pooled_counts()
    assert len(a) == len(b) == 1
    return a[0] - b[0]


def sign_test_p(wins, losses):
    """Two-sided exact sign-test p-value for discordant pairs."""
    d = wins + losses
    if d == 0:
        return 1.0
    k = min(wins, losses)
    tail = sum(math.comb(d, i) for i in range(k + 1)) / 2 ** d
    return min(1.0, 2 * tail)


def max_discordant_still_significant(net, alpha=0.05):
    """Largest discordant total d (same parity as net) with p < alpha,
    given a fixed net advantage of `net` instances."""
    best = None
    d = net
    while d <= 4000:
        wins = (d + net) // 2
        losses = d - wins
        if sign_test_p(wins, losses) < alpha:
            best = d
        elif best is not None and d > best + 200:
            break
        d += 2
    return best


def deepseek_direct_percent():
    """Direct accuracy implied if 57.75% is A-GRC ScreenSpot-Pro."""
    return DS_AGRC - DS_SCREENSPOT_GAIN_PP


def error_reduction(before_percent, gain_pp):
    """Fraction of the original error removed by a pp gain."""
    return gain_pp / (100 - before_percent)


def implied_se_from_p(diff_pp, p_value):
    """Normal-approximation SE (pp) implied by a two-sided p-value."""
    z = NormalDist().inv_cdf(1 - p_value / 2)
    return abs(diff_pp) / z


def ci_from_p(diff_pp, p_value, z=1.96):
    se = implied_se_from_p(diff_pp, p_value)
    return diff_pp - z * se, diff_pp + z * se


def calls_per_correct_ratio():
    """(calls/correct for A-GRC) / (calls/correct for BAMI), DeepSeek."""
    remaining = 1 - DS_CALL_CUT
    return remaining * DS_BAMI / DS_AGRC


def token_remaining(cut):
    return 1 - cut


def accuracy_per_token_gain_bounds():
    """Pooled accuracy ratio divided by token-remaining, for both cuts.

    Only valid if the token cuts are measured against BAMI and if the
    pooled accuracy ratio applied to each benchmark; the abstract
    states neither, so these are bounds under an assumption, not data.
    """
    ratio = QWEN_POOLED_AGRC / QWEN_POOLED_BAMI
    return [ratio / token_remaining(c) for c in (TOKEN_CUT_A, TOKEN_CUT_B)]


def noisy_or(risks):
    """Non-compensatory aggregation: 1 - prod(1 - r_i)."""
    survival = Fraction(1)
    for r in risks:
        survival *= 1 - r
    return 1 - survival


def pooled_decomposition_examples():
    """(weight, ScreenSpot acc, MMBench acc) triples all pooling to
    71.81%: shows the split and per-benchmark accuracies are not
    identified by the pooled number alone."""
    target = QWEN_POOLED_AGRC
    examples = []
    for w in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
        for screen in (Fraction(50), Fraction(60), Fraction(70)):
            mm = (target - w * screen) / (1 - w)
            if 0 <= mm <= 100:
                examples.append((w, screen, mm))
    return examples


def gain_ratio():
    """DeepSeek gain over Qwen gain, same benchmark, same method."""
    return DS_SCREENSPOT_GAIN_PP / QWEN_SCREENSPOT_GAIN_PP
