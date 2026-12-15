import math
import unittest

import numpy as np

import vlt.neuro.vision.oridir as oridir
from vlt.neuro.vision.oridir.index import compute_directionindex, compute_orientationindex


class TestDirspace2orispace(unittest.TestCase):
    def test_pairs(self):
        angles_ori, responses_ori = oridir.dirspace2orispace([0, 90, 180, 270], [1, 2, 3, 4])
        np.testing.assert_allclose(angles_ori, [0, 90])
        np.testing.assert_allclose(responses_ori, [[1, 3], [2, 4]])

    def test_unequal_counts_padded_with_nan(self):
        angles_ori, responses_ori = oridir.dirspace2orispace([90, 0, 180], [2, 1, 3])
        np.testing.assert_allclose(angles_ori, [0, 90])
        np.testing.assert_allclose(responses_ori, [[1, 3], [2, np.nan]])


class TestDoublegaussianfunc(unittest.TestCase):
    def test_known_values(self):
        # [Rsp Rp Rn Op sig]
        p = [1, 10, 5, 30, 20]
        r = oridir.doublegaussianfunc([30, 210, 120, 50], p)
        self.assertAlmostEqual(r[0], 11, places=9)   # Rsp+Rp (the other gaussian is exp(-40.5))
        self.assertAlmostEqual(r[1], 6, places=9)    # Rsp+Rn
        self.assertAlmostEqual(r[2], 1 + 15 * math.exp(-90 ** 2 / 800), places=12)
        self.assertAlmostEqual(r[3], 1 + 10 * math.exp(-0.5) + 5 * math.exp(-160 ** 2 / 800), places=12)

    def test_wraps_around_circle(self):
        p = [0, 10, 0, 350, 20]
        self.assertAlmostEqual(oridir.doublegaussianfunc(10, p), 10 * math.exp(-0.5), places=12)


def _curve(rsp, rp, op, sigma, rn, angles):
    # otfit_carandini order -> doublegaussianfunc order
    return oridir.doublegaussianfunc(angles, [rsp, rp, rn, op, sigma])


class TestIndex2params(unittest.TestCase):
    angles = np.arange(0, 360, 22.5)

    def test_dsi2dirparams_fixed_values(self):
        rsp, rp, op, sigma, rn = oridir.dsi2dirparams(0.5)
        self.assertEqual((rsp, rp, op, sigma), (0, 10, 0, 40))  # sigma is 40 in the MATLAB code
        self.assertEqual(oridir.dsi2dirparams(0.5, sigma=20)[3], 40)  # extra arguments are ignored, as in MATLAB

    def test_dsi2dirparams_gives_requested_dsi(self):
        # the validation loop from the MATLAB help
        for dsi in np.arange(0, 1.01, 0.1):
            shape = _curve(*oridir.dsi2dirparams(dsi), self.angles)
            actual = (shape[0] - shape[8]) / shape[0]
            self.assertAlmostEqual(actual, dsi, delta=2e-4)
            self.assertAlmostEqual(compute_directionindex(self.angles, shape), round(dsi, 2), delta=0.011)

    def test_osi2oriparams_gives_requested_osi(self):
        for osi in np.arange(0.1, 1.01, 0.1):
            rsp, rp, op, sigma, rn = oridir.osi2oriparams(osi)
            self.assertEqual((rp, op, sigma, rn), (10, 0, 20, 10))
            shape = _curve(rsp, rp, op, sigma, rn, self.angles)
            actual = (shape[0] - shape[4]) / shape[0]   # (pref - orth)/pref
            self.assertAlmostEqual(actual, osi, places=10)
            self.assertAlmostEqual(compute_orientationindex(self.angles, shape), round(osi, 2), delta=0.011)

    def test_osi2oriparams_zero(self):
        self.assertEqual(oridir.osi2oriparams(0), (10, 0, 0, 20, 0))
        self.assertEqual(oridir.osi2oriparams2(0), (10, 0, 0, 20, 0))

    def test_osi2oriparams_sigma_option(self):
        rsp, rp, op, sigma, rn = oridir.osi2oriparams(0.5, sigma=40)
        self.assertEqual(sigma, 40)
        shape = _curve(rsp, rp, op, sigma, rn, self.angles)
        self.assertAlmostEqual((shape[0] - shape[4]) / shape[0], 0.5, places=10)

    def test_osi2oriparams2_gives_requested_osi_and_peak_of_10(self):
        for osi in np.arange(0.1, 1.01, 0.1):
            rsp, rp, op, sigma, rn = oridir.osi2oriparams2(osi)
            self.assertEqual(rp, rn)
            shape = _curve(rsp, rp, op, sigma, rn, self.angles)
            self.assertAlmostEqual(shape[0], 10, places=10)
            self.assertAlmostEqual((shape[0] - shape[4]) / shape[0], osi, places=10)


class TestRotatedOriprefStats(unittest.TestCase):
    def test_symmetric_about_reference(self):
        meanangle, dispersion = oridir.rotated_oripref_stats([10, 20, 30], 20)
        self.assertAlmostEqual(meanangle, 0, places=10)
        # doubled angles are -20, 0, 20 degrees; r = (1+2cos(20deg))/3; s = sqrt(2(1-r)) radians
        r = (1 + 2 * math.cos(math.radians(20))) / 3
        self.assertAlmostEqual(dispersion, math.degrees(math.sqrt(2 * (1 - r))), places=10)

    def test_identical_preferences(self):
        meanangle, dispersion = oridir.rotated_oripref_stats([100, 100, 280], 30)  # 280 is 100 in orientation
        self.assertAlmostEqual(meanangle, 70, places=10)
        self.assertAlmostEqual(dispersion, 0, places=5)

    def test_wraps_across_zero(self):
        meanangle, dispersion = oridir.rotated_oripref_stats([170, 10], 0)
        self.assertAlmostEqual(meanangle, 0, places=10)

    def test_reference_taken_mod_180(self):
        a = oridir.rotated_oripref_stats([40, 60], 200)
        b = oridir.rotated_oripref_stats([40, 60], 20)
        np.testing.assert_allclose(a, b)
        self.assertAlmostEqual(a[0], 30, places=10)


class TestRotatedircurve(unittest.TestCase):
    angles = np.arange(0, 360, 45)

    def test_peak_moves_to_assigned_angle(self):
        responses = np.array([1, 2, 3, 4, 5, 6, 7, 8])  # peak at 315
        newcurve = oridir.rotatedircurve(self.angles, responses, 90)
        np.testing.assert_array_equal(newcurve, [6, 7, 8, 1, 2, 3, 4, 5])

    def test_no_shift(self):
        responses = np.array([1, 9, 3, 4, 5, 6, 7, 8])
        np.testing.assert_array_equal(oridir.rotatedircurve(self.angles, responses, 45), responses)

    def test_anchor_responses(self):
        responses = np.array([1, 2, 3, 4, 5, 6, 7, 8])
        anchor = np.array([0, 0, 9, 0, 0, 0, 0, 0])  # peak at 90; move it to 0: shift left by 2
        newcurve = oridir.rotatedircurve(self.angles, responses, 0, anchor)
        np.testing.assert_array_equal(newcurve, [3, 4, 5, 6, 7, 8, 1, 2])


if __name__ == '__main__':
    unittest.main()
