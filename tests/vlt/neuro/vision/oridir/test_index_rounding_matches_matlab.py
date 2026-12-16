import math
import unittest

import numpy as np

import vlt.neuro.vision.oridir.index as index
from vlt.neuro.vision.oridir.index._matlab_round import _matlab_round


class TestMatlabRound(unittest.TestCase):
    def test_halves_go_away_from_zero(self):
        x = [0.5, 1.5, 2.5, 12.5, -0.5, -1.5, -2.5]
        np.testing.assert_array_equal(_matlab_round(x), [1, 2, 3, 13, -1, -2, -3])

    def test_everything_else_is_ordinary_rounding(self):
        x = [0, 0.49, 0.51, 2.4, 2.6, -2.4, -2.6, 7]
        np.testing.assert_array_equal(_matlab_round(x), [0, 0, 1, 2, 3, -2, -3, 7])
        # the largest double below 0.5 must not round up
        self.assertEqual(_matlab_round(0.49999999999999994), 0)

    def test_scalar_nan_inf(self):
        self.assertIsInstance(_matlab_round(2.5), float)
        self.assertTrue(math.isnan(_matlab_round(float('nan'))))
        self.assertEqual(_matlab_round(float('inf')), float('inf'))


class TestIndexesRoundLikeMatlab(unittest.TestCase):
    def test_compute_circularvariance_exact_half(self):
        # orientations 0 and 90, rates 15 and 1: |R| = 14/16, CV = 0.125 exactly.
        # MATLAB: round(12.5)/100 = 0.13 (numpy's round would give 0.12)
        self.assertEqual(index.compute_circularvariance([0, 90], [15, 1]), 0.13)

    def test_compute_dircircularvariance_exact_half(self):
        # directions 0 and 180, rates 15 and 1: the same arithmetic in direction space
        self.assertEqual(index.compute_dircircularvariance([0, 180], [15, 1]), 0.13)

    def test_ordinary_values_unchanged(self):
        angles = np.arange(0, 360, 45)
        rates = np.array([1, 2, 10, 2, 1, 2, 4, 2], dtype=float)
        # (10-4)/10.0001 = 0.59999 -> 0.6 ; (10+4-1-1)/14.0001 = 0.85714 -> 0.86
        self.assertAlmostEqual(index.compute_directionindex(angles, rates), 0.6)
        self.assertAlmostEqual(index.compute_orientationindex(angles, rates), 0.86)
        self.assertAlmostEqual(index.compute_circularvariance([0, 90], [3, 1]), 0.5)


if __name__ == '__main__':
    unittest.main()
