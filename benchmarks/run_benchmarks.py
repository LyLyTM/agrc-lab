"""Print the 7 census tables for the A-GRC abstract."""
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agrc_lab import core


def pct(fr, digits=2):
    return f"{float(fr) * 100:.{digits}f}%"


print("== 1. Pooled counts implied by 71.81% vs 71.55% of 3,388 ==")
a, b = core.pooled_counts()
print(f"A-GRC correct candidates: {a}; BAMI correct candidates: {b}")
print(f"net advantage: {core.net_instances()} instances "
      f"({float(Fraction(9, core.INSTANCES) * 100):.4f} pp exact)")

print("\n== 2. Significance of a net +9 depends on discordant pairs ==")
for wins, losses in [(9, 0), (14, 5), (24, 15), (34, 25), (59, 50)]:
    print(f"discordant {wins}-{losses}: sign-test p = "
          f"{core.sign_test_p(wins, losses):.4f}")
print("largest discordant total still p<0.05:",
      core.max_discordant_still_significant(9))

print("\n== 3. DeepSeek transfer: implied Direct and error removal ==")
direct = core.deepseek_direct_percent()
print(f"implied Direct ScreenSpot-Pro: {float(direct):.2f}%")
print("error removed by +23.66 pp:",
      pct(core.error_reduction(direct, core.DS_SCREENSPOT_GAIN_PP)))
print(f"gain ratio vs Qwen +9.55 pp: {float(core.gain_ratio()):.4f}x")

print("\n== 4. 'Comparable' 57.75 vs 58.25, p=0.580 ==")
se = core.implied_se_from_p(-0.50, core.DS_P_VALUE)
lo, hi = core.ci_from_p(-0.50, core.DS_P_VALUE)
print(f"implied SE ~ {se:.3f} pp; 95% CI for diff [{lo:.2f}, {hi:.2f}] pp")
print("a +-1 pp equivalence margin is NOT established by this CI")

print("\n== 5. Cost side: tokens and API calls ==")
for cut in (core.TOKEN_CUT_A, core.TOKEN_CUT_B, core.DS_CALL_CUT):
    print(f"cut {pct(cut, 1)} -> remaining {pct(core.token_remaining(cut), 1)}")
print("DeepSeek calls per correct vs BAMI:",
      f"{float(core.calls_per_correct_ratio()):.4f}x")
lo, hi = core.accuracy_per_token_gain_bounds()
print(f"accuracy/token gain bounds (assumption-laden): "
      f"{float(lo):.4f}x .. {float(hi):.4f}x")

print("\n== 6. Pooled 71.81% does not identify the split ==")
for w, screen, mm in core.pooled_decomposition_examples():
    print(f"weight {float(w):.2f}, ScreenSpot {float(screen):.1f}%, "
          f"MMBench {float(mm):.2f}% -> pooled 71.81%")

print("\n== 7. Toy Noisy-OR risk aggregation ==")
for risks in [(Fraction(9, 10), Fraction(0)),
              (Fraction(1, 2), Fraction(1, 2)),
              (Fraction(1, 2),) * 4,
              (Fraction(1, 10),) * 7]:
    label = ", ".join(str(float(r)) for r in risks)
    print(f"risks [{label}] -> {float(core.noisy_or(risks)):.4f}")
