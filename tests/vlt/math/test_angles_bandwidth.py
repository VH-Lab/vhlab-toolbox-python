import math
import unittest

import numpy as np

import vlt.math


class TestAngdiff(unittest.TestCase):
    def test_matlab_help_examples(self):
        self.assertEqual(vlt.math.angdiff(0 - 90), 90)
        self.assertEqual(vlt.math.angdiff(90 - 0), 90)
        self.assertEqual(vlt.math.angdiff(10 - 359), 11)
        self.assertEqual(vlt.math.angdiff(10 - 360), 10)

    def test_array_keeps_shape(self):
        a = np.array([[0, 180, 350], [-350, 190, 360]])
        np.testing.assert_allclose(vlt.math.angdiff(a), [[0, 180, 10], [10, 170, 0]])


class TestAngdiffwrapsign(unittest.TestCase):
    def test_wrap_180(self):
        # > wrap/2 has wrap subtracted; <= -wrap/2 has wrap added; the rest is unchanged
        out = vlt.math.angdiffwrapsign([100, -100, 45, 90, -90, 0], 180)
        np.testing.assert_allclose(out, [-80, 80, 45, 90, 90, 0])

    def test_scalar_and_input_not_modified(self):
        self.assertEqual(vlt.math.angdiffwrapsign(170, 180), -10)
        a = np.array([170.0, 10.0])
        vlt.math.angdiffwrapsign(a, 180)
        np.testing.assert_allclose(a, [170, 10])


class TestDegRad(unittest.TestCase):
    def test_deg2rad(self):
        self.assertAlmostEqual(vlt.math.deg2rad(180), math.pi)
        np.testing.assert_allclose(vlt.math.deg2rad([0, 90, 360]), [0, math.pi / 2, 2 * math.pi])

    def test_rad2deg(self):
        self.assertAlmostEqual(vlt.math.rad2deg(math.pi), 180)
        np.testing.assert_allclose(vlt.math.rad2deg(np.array([0, math.pi / 4])), [0, 45])


class TestBandwidth(unittest.TestCase):
    def test_octaves(self):
        self.assertAlmostEqual(vlt.math.bandwidth(1, 4), 2)
        self.assertAlmostEqual(vlt.math.bandwidth(0.5, 0.25), -1)

    def test_nan_or_inf_gives_inf(self):
        for low, high in [(float('nan'), 4), (float('inf'), 4), (-float('inf'), 4),
                          (1, float('nan')), (1, float('inf')), (1, -float('inf'))]:
            self.assertEqual(vlt.math.bandwidth(low, high), float('inf'))

    def test_zero_low(self):
        # log2(4/0) is Inf in MATLAB
        self.assertEqual(vlt.math.bandwidth(0, 4), float('inf'))


if __name__ == '__main__':
    unittest.main()
