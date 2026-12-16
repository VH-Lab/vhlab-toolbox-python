"""The fit indexes and tuning width match vhlab-toolbox-matlab, quirks included.

The expected values are worked out here by following the MATLAB code line by
line with 1-based indexes, not by calling the functions under test.
"""
import unittest

import numpy as np

from vlt.neuro.vision.oridir.index import (
    compute_tuningwidth, fit2fitdi, fit2fitdidiffsum, fit2fitoi, fit2fitoidiffsum)


def double_gaussian(angles, rsp, rp, rn, op, sigma):
    def angdiff(a):
        a = np.mod(a, 360)
        return np.minimum(a, 360 - a)
    return (rsp + rp * np.exp(-angdiff(angles - op) ** 2 / (2 * sigma ** 2))
            + rn * np.exp(-angdiff(angles - op - 180) ** 2 / (2 * sigma ** 2)))


def matlab_fit_values(R):
    """Rpref, Rnull, Rorth1, Rorth2 as the MATLAB functions read them."""
    directions = list(R[0])
    responses = list(R[1])
    one_based = {i + 1: v for i, v in enumerate(responses)}
    Ot = max(one_based, key=lambda i: (one_based[i], -i))  # first maximum

    def findclosest(v):
        best = min(range(1, len(directions) + 1), key=lambda i: (abs(directions[i - 1] - v), i))
        return best

    return (one_based[findclosest(Ot)], one_based[findclosest((Ot + 180) % 360)],
            one_based[findclosest((Ot + 90) % 360)], one_based[findclosest((Ot - 90) % 360)])


class TestFitIndexesMatchMatlab(unittest.TestCase):

    def check(self, R):
        rp, rn, o1, o2 = matlab_fit_values(R)
        self.assertAlmostEqual(fit2fitdi(R), (rp - rn) / rp, places=12)
        self.assertAlmostEqual(fit2fitdidiffsum(R), (rp - rn) / (rp + rn), places=12)
        self.assertAlmostEqual(fit2fitoi(R), (rp + rn - o1 - o2) / (rp + rn), places=12)
        self.assertAlmostEqual(fit2fitoidiffsum(R), (rp + rn - o1 - o2) / (rp + rn + o1 + o2), places=12)

    def test_one_degree_fits(self):
        angles = np.arange(0, 360)
        for op in (0, 30, 137, 200, 359):
            with self.subTest(op=op):
                self.check(np.vstack([angles, double_gaussian(angles, 1, 10, 4, op, 20)]))

    def test_peak_index_is_read_as_an_angle(self):
        # Peak at 90 degrees, the 91st sample: MATLAB reads the fit at 91 and
        # 271 degrees, not at 90 and 270.
        angles = np.arange(0, 360)
        resp = double_gaussian(angles, 1, 10, 4, 90, 20)
        R = np.vstack([angles, resp])
        self.assertAlmostEqual(fit2fitdi(R), (resp[91] - resp[271]) / resp[91], places=12)
        self.assertNotAlmostEqual(fit2fitdi(R), (resp[90] - resp[270]) / resp[90], places=6)

    def test_coarse_directions(self):
        # Peak at 90 degrees is the 3rd sample; the direction closest to
        # "3 degrees" is 0, and the one closest to 183 is 180.
        angles = np.arange(0, 360, 45)
        resp = np.array([2.0, 5.0, 10.0, 5.0, 1.0, 0.5, 3.0, 0.5])
        R = np.vstack([angles, resp])
        self.assertAlmostEqual(fit2fitdi(R), (2.0 - 1.0) / 2.0, places=12)
        self.assertAlmostEqual(fit2fitdidiffsum(R), (2.0 - 1.0) / (2.0 + 1.0), places=12)
        # orthogonal: closest to 93 is 90 (10.0), closest to mod(-87,360)=273 is 270 (3.0)
        self.assertAlmostEqual(fit2fitoi(R), (2.0 + 1.0 - 10.0 - 3.0) / (2.0 + 1.0), places=12)
        self.check(R)

    def test_zero_denominators_follow_matlab(self):
        angles = np.arange(0, 360)
        zeros = np.vstack([angles, np.zeros(360)])
        self.assertTrue(np.isnan(fit2fitdi(zeros)))          # 0/0
        self.assertTrue(np.isnan(fit2fitoidiffsum(zeros)))
        resp = np.zeros(360)
        resp[181] = -1.0                                      # Rpref is 0, Rnull is -1
        R = np.vstack([angles, resp])
        self.assertEqual(fit2fitdi(R), np.inf)                # (0 - -1)/0


def matlab_tuningwidth(angles, rates):
    """compute_tuningwidth of vhlab-toolbox-matlab, with 1-based lists."""
    ext_angles = list(angles) + [a + 360 for a in angles] + [720]
    ext_rates = list(rates) + list(rates) + [rates[0]]
    intrates = {}  # 1-based
    for k, x in enumerate(range(0, 721)):
        intrates[k + 1] = float(np.interp(x, ext_angles, ext_rates, left=np.nan, right=np.nan))
    window = {i: intrates[i] for i in range(181, 541) if not np.isnan(intrates[i])}
    first = min(i for i in window if window[i] == max(window.values()))
    maxrate = window[first]
    pref = (first - 180) + 179
    halfheight = maxrate / np.sqrt(2)
    if min(v - halfheight for v in intrates.values() if not np.isnan(v)) > 0:
        return 90

    def findclosest(lo, hi):
        idx = [i for i in range(lo, hi + 1) if not np.isnan(intrates[i])]
        best = min(idx, key=lambda i: (abs(intrates[i] - halfheight), i))
        return best - lo + 1

    left = findclosest(pref - 90, pref) + pref - 90 - 2
    right = findclosest(pref, pref + 90) + pref - 2
    return min((right - left) / 2.0, 90)


class TestTuningWidthMatchesMatlab(unittest.TestCase):

    def test_curves(self):
        angles = np.arange(0, 360, 22.5)
        for op, sigma, rn in ((0, 20, 4), (45, 15, 0), (90, 30, 10), (200, 25, 2), (337.5, 10, 5)):
            with self.subTest(op=op, sigma=sigma):
                rates = double_gaussian(angles, 0.5, 10, rn, op, sigma)
                self.assertEqual(compute_tuningwidth(angles, rates), matlab_tuningwidth(angles, rates))

    def test_flat_curve_is_90(self):
        angles = np.arange(0, 360, 45)
        self.assertEqual(compute_tuningwidth(angles, np.ones(8)), 90)

    def test_angles_that_do_not_start_at_zero(self):
        # nothing is extrapolated below the first angle
        angles = np.arange(22.5, 360, 45)
        rates = double_gaussian(angles, 0.5, 10, 3, 112.5, 20)
        self.assertEqual(compute_tuningwidth(angles, rates), matlab_tuningwidth(angles, rates))


if __name__ == '__main__':
    unittest.main()
