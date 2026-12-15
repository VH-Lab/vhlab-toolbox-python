import math
import unittest

import numpy as np

import vlt.neuro.vision.contrast as contrast
import vlt.neuro.vision.contrast.indexes as indexes
from vlt.fit import naka_rushton_func

C = np.arange(0, 1.0001, 0.05)
CFIT = np.arange(101) / 100


class TestNakaRushtonFit(unittest.TestCase):
    def test_help_example_four_parameters(self):
        r = 10 * naka_rushton_func(C, 0.45, 1.5, 1)
        rm, c50, n, s = contrast.naka_rushton_fit(C, r)
        np.testing.assert_allclose([rm, c50, n, s], [10, 0.45, 1.5, 1], rtol=1e-4, atol=1e-4)

    def test_saturating_curve(self):
        r = 12 * naka_rushton_func(C, 0.3, 2, 1.6)
        rm, c50, n, s = contrast.naka_rushton_fit(C, r, nargout=4)
        np.testing.assert_allclose([rm, c50, n, s], [12, 0.3, 2, 1.6], rtol=1e-3)

    def test_two_outputs_fixes_n_and_s(self):
        r = 10 * naka_rushton_func(C, 0.3)
        rm, c50, n, s = contrast.naka_rushton_fit(C, r, nargout=2)
        np.testing.assert_allclose([rm, c50], [10, 0.3], rtol=1e-5)
        self.assertEqual((n, s), (1, 1))
        # a curve with n=3 cannot be fit exactly, and n must stay 1
        rm, c50, n, s = contrast.naka_rushton_fit(C, 10 * naka_rushton_func(C, 0.3, 3), nargout=2)
        self.assertEqual((n, s), (1, 1))

    def test_three_outputs_fixes_s(self):
        r = 7 * naka_rushton_func(C, 0.2, 2.5)
        rm, c50, n, s = contrast.naka_rushton_fit(C, r, nargout=3)
        np.testing.assert_allclose([rm, c50, n], [7, 0.2, 2.5], rtol=1e-4)
        self.assertEqual(s, 1)

    def test_noisy_data(self):
        rng = np.random.default_rng(0)
        c = np.tile(C, 20)
        r = 10 * naka_rushton_func(c, 0.4, 2) + rng.normal(0, 0.2, c.size)
        rm, c50, n, s = contrast.naka_rushton_fit(c, r, nargout=3)
        np.testing.assert_allclose([rm, c50, n], [10, 0.4, 2], rtol=0.05)

    def test_bounds_respected_and_options(self):
        r = 10 * naka_rushton_func(C, 0.45, 1.5)
        rm, c50, n, s = contrast.naka_rushton_fit(C, r, max_N=1.2, max_rmax=9)
        self.assertLessEqual(n, 1.2 + 1e-12)
        self.assertLessEqual(rm, 9 + 1e-12)
        self.assertGreaterEqual(s, 1)
        self.assertLessEqual(s, 2.5)
        # equal bounds hold a parameter fixed
        rm, c50, n, s = contrast.naka_rushton_fit(C, r, min_c50=0.5, max_c50=0.5)
        self.assertEqual(c50, 0.5)
        with self.assertRaises(TypeError):
            contrast.naka_rushton_fit(C, r, not_an_option=1)


class TestContrastIndexes(unittest.TestCase):
    def test_c50interpolated(self):
        self.assertAlmostEqual(indexes.c50interpolated([0, 1], [0, 10]), 0.5)
        # 10c/(c+0.2): max at c=1 is 8.33; half of that is reached at c=0.1429 -> first 0.01 step is 0.15
        r = 10 * naka_rushton_func(CFIT, 0.2)
        self.assertAlmostEqual(indexes.c50interpolated(CFIT, r), 0.15)

    def test_c50interpolated_percent(self):
        r = 10 * naka_rushton_func(CFIT, 0.2)
        self.assertAlmostEqual(indexes.c50interpolated(100 * CFIT, r), 15)

    def test_c50interpolated_partial_range_and_bad_input(self):
        # contrasts tested only from 0.2 to 0.8; outside that is ignored.
        # Half of the maximum is at c=0.5 exactly, so round-off decides between 0.5 and 0.51.
        self.assertAlmostEqual(indexes.c50interpolated([0.2, 0.8], [0, 6]), 0.5, delta=0.0101)
        with self.assertRaises(ValueError):
            indexes.c50interpolated(np.ones((2, 2)), [1, 2, 3, 4])

    def test_contrastfit2c50(self):
        r = 3 + 10 * naka_rushton_func(CFIT, 0.2)  # offset at 0 contrast is removed
        self.assertAlmostEqual(indexes.contrastfit2c50(CFIT, r), 0.15)
        self.assertAlmostEqual(indexes.contrastfit2c50(100 * CFIT, r), 15)

    def test_contrastfit2relativemaximumgain(self):
        rmg, cvalue = indexes.contrastfit2relativemaximumgain(CFIT, 5 * CFIT)
        self.assertAlmostEqual(rmg, 1)
        # normalized response is 1.2c/(c+0.2); steepest in the first step: (1.2*0.01/0.21)/0.01
        r = 10 * naka_rushton_func(CFIT, 0.2)
        rmg, cvalue = indexes.contrastfit2relativemaximumgain(CFIT, r)
        self.assertAlmostEqual(rmg, 1.2 / 0.21)
        self.assertEqual(cvalue, 0)
        rmg_percent, _ = indexes.contrastfit2relativemaximumgain(100 * CFIT, r)
        self.assertAlmostEqual(rmg_percent, 1.2 / 0.21)

    def test_contrastfit2relativemaximumgain_location(self):
        r = np.concatenate([np.zeros(50), np.arange(51) / 50])  # flat to c=0.49, then slope 2
        rmg, cvalue = indexes.contrastfit2relativemaximumgain(CFIT, r)
        self.assertAlmostEqual(rmg, 2)
        self.assertGreaterEqual(cvalue, 49)

    def test_contrastfit2saturationindex(self):
        self.assertAlmostEqual(indexes.contrastfit2saturationindex([0, 0.5, 1], [0, 10, 8]), 0.2)
        self.assertAlmostEqual(indexes.contrastfit2saturationindex([0, 50, 100], [2, 10, 10]), 0)
        self.assertTrue(math.isnan(indexes.contrastfit2saturationindex([0, 0.5, 1], [3, 3, 3])))
        self.assertTrue(math.isnan(indexes.contrastfit2saturationindex([0, 0.5, 1], [3, 2, 1])))

    def test_contrastfit2sensitivity(self):
        # 10c/(c+0.3) >= 2  <=>  c >= 0.075
        s, c_criterion = indexes.contrastfit2sensitivity([10, 0.3], 2)
        self.assertAlmostEqual(c_criterion, 0.075, delta=1.01e-4)
        self.assertAlmostEqual(s, 1 / c_criterion)
        # with n = 2: 10c^2/(c^2+0.09) >= 0.5  <=>  c >= 0.06882
        s, c_criterion = indexes.contrastfit2sensitivity([10, 0.3, 2], 0.5)
        self.assertAlmostEqual(c_criterion, 0.0689, delta=1e-9)

    def test_contrastfit2sensitivity_never_reached(self):
        s, c_criterion = indexes.contrastfit2sensitivity([10, 0.3], 100)
        self.assertEqual((s, c_criterion), (0, float('inf')))


class TestFitindexes(unittest.TestCase):
    contrasts = np.array([0, 0.02, 0.04, 0.08, 0.16, 0.32, 0.64, 1])

    def _respstruct(self, rm, c50, n=1, s=1, blank_std=0.5, ntrials=5):
        mean = rm * naka_rushton_func(self.contrasts, c50, n, s)
        curve = np.vstack([self.contrasts, mean, 0.1 * np.ones(8), 0.05 * np.ones(8)])
        return {'curve': curve, 'ind': [np.zeros(ntrials) for _ in range(8)],
                'blankresp': [0, blank_std, blank_std / math.sqrt(ntrials)]}

    def test_three_terms(self):
        fi = indexes.fitindexes(self._respstruct(10, 0.3, 2), 3)
        self.assertEqual(sorted(fi.keys()), sorted(['fit_parameters', 'fit', 'r2', 'empirical_C50',
                                                    'relative_max_gain', 'saturation_index', 'sensitivity']))
        np.testing.assert_allclose(fi['fit_parameters'], [10, 0.3, 2], rtol=1e-4)
        self.assertEqual(fi['fit'].shape, (2, 101))
        np.testing.assert_allclose(fi['fit'][0], CFIT)
        np.testing.assert_allclose(fi['fit'][1], 10 * naka_rushton_func(CFIT, 0.3, 2), rtol=1e-3, atol=1e-4)
        self.assertAlmostEqual(fi['r2'], 1, places=8)
        # fit at c=1 is 10/1.09 = 9.174; half (4.587) is first reached at c = 0.28
        #   (10c^2/(c^2+0.09) >= 4.587 <=> c >= 0.2761)
        self.assertAlmostEqual(fi['empirical_C50'], 0.28)
        self.assertAlmostEqual(fi['saturation_index'], 0, places=8)
        self.assertEqual(fi['sensitivity'].shape, (10,))
        # criterion 1 x 0.5: first c with response >= 0.5 is 0.0689 (see TestContrastIndexes)
        self.assertAlmostEqual(fi['sensitivity'][0], 1 / 0.0689, delta=0.05)
        self.assertTrue(np.all(np.diff(fi['sensitivity']) < 0))  # higher criteria, lower sensitivity

    def test_two_and_four_terms(self):
        fi = indexes.fitindexes(self._respstruct(10, 0.3), 2)
        np.testing.assert_allclose(fi['fit_parameters'], [10, 0.3], rtol=1e-4)
        fi = indexes.fitindexes(self._respstruct(10, 0.3, 2, 1.5), 4)
        np.testing.assert_allclose(fi['fit_parameters'], [10, 0.3, 2, 1.5], rtol=1e-2)
        self.assertAlmostEqual(fi['r2'], 1, places=6)
        # supersaturating: response at 100% contrast is below the peak
        self.assertGreater(fi['saturation_index'], 0.1)

    def test_zero_control_stddev(self):
        # 5 trials: std([1 0 0 0 0 0]) = sqrt(1/6)
        fi = indexes.fitindexes(self._respstruct(10, 0.3, blank_std=0, ntrials=5), 2)
        expected, _ = indexes.contrastfit2sensitivity(fi['fit_parameters'], math.sqrt(1 / 6))
        self.assertAlmostEqual(fi['sensitivity'][0], expected)

    def test_bad_fitterms(self):
        with self.assertRaises(ValueError):
            indexes.fitindexes(self._respstruct(10, 0.3), 5)


if __name__ == '__main__':
    unittest.main()
