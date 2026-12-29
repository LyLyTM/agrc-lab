import unittest
from fractions import Fraction

from agrc_lab import core


class TestPooledCounts(unittest.TestCase):
    def test_counts_unique(self):
        a, b = core.pooled_counts()
        self.assertEqual(a, [2433])
        self.assertEqual(b, [2424])

    def test_net_nine_instances(self):
        self.assertEqual(core.net_instances(), 9)

    def test_exact_diff_pp(self):
        diff = Fraction(9, core.INSTANCES) * 100
        self.assertAlmostEqual(float(diff), 0.2656, places=3)

    def test_significance_depends_on_discordant(self):
        # 9-0 discordant: strongly significant; 59-50: not at all.
        self.assertLess(core.sign_test_p(9, 0), 0.01)
        self.assertGreater(core.sign_test_p(59, 50), 0.3)

    def test_max_discordant(self):
        d = core.max_discordant_still_significant(9)
        self.assertIsNotNone(d)
        self.assertLess(d, 60)


class TestDeepSeek(unittest.TestCase):
    def test_direct_implied(self):
        self.assertEqual(core.deepseek_direct_percent(),
                         Fraction(3409, 100))

    def test_error_reduction(self):
        r = core.error_reduction(core.deepseek_direct_percent(),
                                 core.DS_SCREENSPOT_GAIN_PP)
        self.assertAlmostEqual(float(r), 0.3590, places=3)

    def test_gain_ratio(self):
        self.assertAlmostEqual(float(core.gain_ratio()), 2.4775, places=3)

    def test_ci_from_p(self):
        lo, hi = core.ci_from_p(-0.50, core.DS_P_VALUE)
        self.assertAlmostEqual(lo, -2.27, places=2)
        self.assertAlmostEqual(hi, 1.27, places=2)

    def test_calls_per_correct(self):
        self.assertAlmostEqual(float(core.calls_per_correct_ratio()),
                               0.5820, places=3)


class TestTokens(unittest.TestCase):
    def test_remaining(self):
        self.assertEqual(core.token_remaining(core.TOKEN_CUT_A),
                         Fraction(576, 1000))
        self.assertEqual(core.token_remaining(core.TOKEN_CUT_B),
                         Fraction(546, 1000))

    def test_accuracy_per_token_bounds(self):
        lo, hi = core.accuracy_per_token_gain_bounds()
        self.assertAlmostEqual(float(lo), 1.7424, places=3)
        self.assertAlmostEqual(float(hi), 1.8382, places=3)


class TestModels(unittest.TestCase):
    def test_noisy_or_dominance(self):
        self.assertEqual(core.noisy_or([Fraction(9, 10), Fraction(0)]),
                         Fraction(9, 10))
        self.assertEqual(core.noisy_or([Fraction(1, 2)] * 2),
                         Fraction(3, 4))
        self.assertGreater(core.noisy_or([Fraction(1, 2)] * 4),
                           Fraction(9, 10))

    def test_pooled_not_identified(self):
        examples = core.pooled_decomposition_examples()
        self.assertGreaterEqual(len(examples), 6)
        for w, screen, mm in examples:
            self.assertEqual(w * screen + (1 - w) * mm,
                             core.QWEN_POOLED_AGRC)

    def test_qwen_error_reduction_depends_on_base(self):
        # Same +9.55 pp removes more of the error from a higher base.
        low = core.error_reduction(Fraction(30),
                                   core.QWEN_SCREENSPOT_GAIN_PP)
        high = core.error_reduction(Fraction(60),
                                    core.QWEN_SCREENSPOT_GAIN_PP)
        self.assertLess(low, high)
        self.assertAlmostEqual(float(low), 0.1364, places=3)
        self.assertAlmostEqual(float(high), 0.2388, places=3)


if __name__ == "__main__":
    unittest.main()
