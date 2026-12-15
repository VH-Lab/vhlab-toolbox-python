import unittest

import numpy as np

import vlt.fit


class TestNakaRushtonFunc(unittest.TestCase):
    def test_half_at_c50(self):
        self.assertAlmostEqual(vlt.fit.naka_rushton_func(0.5, 0.5), 0.5)

    def test_exponent(self):
        # 1^2/(1^2+0.5^2) = 0.8
        self.assertAlmostEqual(vlt.fit.naka_rushton_func(1, 0.5, 2), 0.8)

    def test_saturation(self):
        # c^n/(c^(s*n)+c50^(s*n)) with c=c50=0.5, n=1, s=2: 0.5/(0.25+0.25) = 1
        self.assertAlmostEqual(vlt.fit.naka_rushton_func(0.5, 0.5, 1, 2), 1.0)

    def test_negative_contrast_gives_negative_response(self):
        self.assertAlmostEqual(vlt.fit.naka_rushton_func(-0.5, 0.5), -0.5)

    def test_vector(self):
        r = vlt.fit.naka_rushton_func(np.array([0, 0.2, 1]), 0.2)
        np.testing.assert_allclose(r, [0, 0.5, 1 / 1.2])


if __name__ == '__main__':
    unittest.main()
