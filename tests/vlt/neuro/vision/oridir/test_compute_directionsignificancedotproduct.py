import math
import unittest

import numpy as np

from vlt.neuro.vision.oridir.index import compute_directionsignificancedotproduct


class TestComputeDirectionSignificanceDotProduct(unittest.TestCase):
    angles = np.arange(0, 360, 45)

    def _rates(self):
        rng = np.random.default_rng(3)
        base = np.array([1, 2, 10, 2, 1, 2, 4, 2], dtype=float)
        return base + rng.normal(0, 1, (8, 8))

    def test_known_value(self):
        # dot products 1, 2, 3 (responses only at 90 degrees): t = 2/(1/sqrt(3)), 2 d.f.
        rates = np.zeros((3, 8))
        rates[:, 2] = [1, 2, 3]
        p = compute_directionsignificancedotproduct(self.angles, rates)
        t = 2 * math.sqrt(3)
        expected = 1 - t / math.sqrt(t * t + 2)  # two-sided p for Student's t with 2 d.f.
        self.assertAlmostEqual(p, expected, places=10)

    def test_nan_trial_gives_nan_as_in_matlab(self):
        # MATLAB: avg_rates = mean(rates,1) does not skip NaN, so one NaN response
        # makes the orientation vector, every dot product, and so P, NaN.
        # (ttest drops the NaN values and is left with none.)
        rates = self._rates()
        self.assertLess(compute_directionsignificancedotproduct(self.angles, rates), 0.05)
        rates[3, 5] = np.nan
        self.assertTrue(math.isnan(compute_directionsignificancedotproduct(self.angles, rates)))

    def test_single_trial_gives_nan(self):
        rates = np.array([[1, 2, 10, 2, 1, 2, 4, 2]], dtype=float)
        self.assertTrue(math.isnan(compute_directionsignificancedotproduct(self.angles, rates)))


if __name__ == '__main__':
    unittest.main()
