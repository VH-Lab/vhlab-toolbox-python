import math
import unittest

import numpy as np

import vlt.neuro.vision.oridir.index as index
from vlt.neuro.vision.oridir import doublegaussianfunc

ANGLES = np.arange(0, 360, 45)


def _rates(**at):
    r = np.zeros(len(ANGLES))
    for k, v in at.items():
        r[list(ANGLES).index(int(k[1:]))] = v
    return r


class TestVectorIndexes(unittest.TestCase):
    def test_compute_orientationvector(self):
        self.assertAlmostEqual(index.compute_orientationvector([0, 90], [1, 0]), 1 + 0j)
        self.assertAlmostEqual(index.compute_orientationvector([0, 45, 90, 135], [0, 3, 0, 0]), 3j)
        # all the way around the clock: divided by 2
        self.assertAlmostEqual(index.compute_orientationvector([0, 90, 180, 270], [1, 0, 1, 0]), 1 + 0j)

    def test_compute_orientationvector_trials(self):
        v = index.compute_orientationvector([0, 45, 90, 135], [[1, 0, 0, 0], [0, 0, 2, 0]])
        np.testing.assert_allclose(v, [1, -2], atol=1e-12)

    def test_compute_dirvecconstrainedori(self):
        # 10 at 90 degrees, 5 at 270: orientation axis is 90/270
        di, pref, dv = index.compute_dirvecconstrainedori(ANGLES, _rates(a90=10, a270=5))
        self.assertAlmostEqual(di, 0.5)
        self.assertAlmostEqual(pref, 90)
        self.assertAlmostEqual(dv, 0.5j)

    def test_compute_dirvecconstrainedori_other_way(self):
        di, pref, dv = index.compute_dirvecconstrainedori(ANGLES, _rates(a90=5, a270=10))
        self.assertAlmostEqual(di, 0.5)
        self.assertAlmostEqual(pref, 270)
        self.assertAlmostEqual(dv, -0.5j)

    def test_compute_dirvecconstrainedori_one_direction_only(self):
        di, pref, dv = index.compute_dirvecconstrainedori(ANGLES, _rates(a45=7))
        self.assertAlmostEqual(di, 1)
        self.assertAlmostEqual(pref, 45)

    def test_compute_dirvecdotorivec(self):
        # unit orientation vector is i; direction vector is (10i - 5i)/15 = i/3
        self.assertAlmostEqual(index.compute_dirvecdotorivec(ANGLES, _rates(a90=10, a270=5)), math.sqrt(1 / 3))
        self.assertAlmostEqual(index.compute_dirvecdotorivec(ANGLES, _rates(a90=10)), 1)
        self.assertAlmostEqual(index.compute_dirvecdotorivec(ANGLES, _rates(a90=10, a270=10)), 0)


class TestComputeHalfwidth(unittest.TestCase):
    def test_triangle(self):
        low, maxv, high = index.compute_halfwidth([0, 1, 2], [0, 1, 0])
        self.assertAlmostEqual(low, 0.5, delta=0.0041)
        self.assertAlmostEqual(maxv, 1, delta=1e-12)
        self.assertAlmostEqual(high, 1.5, delta=0.0041)

    def test_asymmetric(self):
        # rises 0->4 over [0,2], falls 4->0 over [2,10]; half height 2 at x=1 and x=6
        low, maxv, high = index.compute_halfwidth([0, 2, 10], [0, 4, 0])
        self.assertAlmostEqual(low, 1, delta=0.021)
        self.assertAlmostEqual(maxv, 2, delta=1e-12)
        self.assertAlmostEqual(high, 6, delta=0.021)

    def test_never_below_half(self):
        low, maxv, high = index.compute_halfwidth([0, 1, 2], [3, 4, 3])
        self.assertTrue(math.isnan(low))
        self.assertEqual(maxv, 1)
        self.assertTrue(math.isnan(high))

    def test_many_points_used_as_is(self):
        x = np.linspace(0, 10, 1001)
        y = np.exp(-(x - 5) ** 2 / 2)
        low, maxv, high = index.compute_halfwidth(x, y)
        hw = math.sqrt(2 * math.log(2))
        self.assertAlmostEqual(maxv, 5)
        self.assertAlmostEqual(low, 5 - hw, delta=0.01)
        self.assertAlmostEqual(high, 5 + hw, delta=0.01)


class TestFitIndexes(unittest.TestCase):
    # [Rsp Rp Op sigma Rn], the order of vlt.fit.otfit_carandini
    fitparams = [1, 10, 90, 20, 5]

    def test_fit2fitdibr(self):
        # Rpref = 11, Rnull = 6 (the far gaussians are ~exp(-40))
        self.assertAlmostEqual(index.fit2fitdibr(self.fitparams, 0), 5 / 11, places=12)
        self.assertAlmostEqual(index.fit2fitdibr(self.fitparams, 2), 5 / 9, places=12)
        # blank above the null response: denominator is Rpref - Rnull
        self.assertAlmostEqual(index.fit2fitdibr(self.fitparams, 8), 1, places=12)
        # third argument is accepted and ignored
        self.assertEqual(index.fit2fitdibr(self.fitparams, 0, [1, 2, 3]), index.fit2fitdibr(self.fitparams, 0))

    def test_fit2fitdibr_orig(self):
        self.assertAlmostEqual(index.fit2fitdibr_orig(self.fitparams, 2), 5 / 9, places=12)

    def test_fit2fitdr_angle(self):
        # blank 1: response is 10 at 90 and 5 at 270
        self.assertAlmostEqual(index.fit2fitdr_angle(self.fitparams, 1, 90), 2 / 3, places=12)
        self.assertAlmostEqual(index.fit2fitdr_angle(self.fitparams, 1, 270), 1 / 3, places=12)
        # blank above the opposite response: it is rectified to 0
        self.assertAlmostEqual(index.fit2fitdr_angle(self.fitparams, 7, 90), 1, places=12)

    def test_fit2pref_null_orth(self):
        angs = np.arange(360)
        r = doublegaussianfunc(angs, [0, 10, 5, 90, 20])  # peak 10 at 90, 5 at 270
        R = np.vstack([angs, r])
        self.assertAlmostEqual(index.fit2pref(R), 10, places=12)
        # MATLAB uses the 1-based index of the peak (91) as the preferred angle,
        # so "null" is read at 271 and "orth" at 181 and 1.
        self.assertEqual(index.fit2null(R), r[271])
        self.assertAlmostEqual(index.fit2null(R), 5 * math.exp(-1 / 800), places=12)
        self.assertEqual(index.fit2orth(R), (r[181] + r[1]) / 2)
        self.assertAlmostEqual(index.fit2orth(R),
                               7.5 * (math.exp(-91 ** 2 / 800) + math.exp(-89 ** 2 / 800)), places=12)

    def test_single_row_input(self):
        angs = np.arange(360)
        r = doublegaussianfunc(angs, [2, 10, 5, 200, 30])
        R = np.vstack([angs, r])
        for f in (index.fit2pref, index.fit2null, index.fit2orth):
            self.assertEqual(f(r), f(R))
            self.assertEqual(f(r[np.newaxis, :]), f(R))


if __name__ == '__main__':
    unittest.main()
