import unittest

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

import vlt.neuro.vision.oridir.plot as oplot


class TestPolarplotDir(unittest.TestCase):
    def tearDown(self):
        plt.close('all')

    def test_outputs(self):
        angles = np.arange(0, 360, 45)
        responses = np.array([0, 0, 10, 0, 0, 0, 0, 0])  # 10 at 90 degrees
        h, outputs = oplot.polarplot_dir(angles, responses)
        self.assertAlmostEqual(outputs['meanvector'], 10j)
        self.assertAlmostEqual(outputs['vectormag'], 10)
        self.assertAlmostEqual(outputs['vectorpref'], 90)
        self.assertAlmostEqual(outputs['dircircularvariance'], 0)
        self.assertAlmostEqual(outputs['dvco_di'], 1)
        self.assertAlmostEqual(outputs['dvco_pref'], 90)
        self.assertIsNone(outputs['h_meanvector'])
        self.assertIsNone(outputs['h_circularvariance'])
        # the curve is closed: last point repeats the first
        self.assertEqual(len(h.get_xdata()), len(angles) + 1)
        np.testing.assert_allclose(h.get_xdata()[:-1], np.deg2rad(angles))
        np.testing.assert_allclose(h.get_ydata(), np.append(responses, responses[0]))

    def test_compass_style_is_zero_up_clockwise(self):
        h, _ = oplot.polarplot_dir([0, 90, 180, 270], [1, 2, 3, 4])
        ax = h.axes
        self.assertEqual(ax.get_theta_direction(), -1)
        self.assertAlmostEqual(ax.get_theta_offset(), np.pi / 2)
        self.assertEqual([t.get_text() for t in ax.get_xticklabels()],
                         ['%d\N{DEGREE SIGN}' % d for d in range(0, 360, 45)])

    def test_cartesian_style(self):
        h, _ = oplot.polarplot_dir([0, 90, 180, 270], [1, 2, 3, 4], style='cartesian')
        self.assertEqual(h.axes.get_theta_direction(), 1)
        self.assertAlmostEqual(h.axes.get_theta_offset(), 0)
        with self.assertRaises(ValueError):
            oplot.polarplot_dir([0, 90], [1, 2], style='sideways')

    def test_optional_vectors(self):
        fig = plt.figure()
        ax = fig.add_subplot(projection='polar')
        h, outputs = oplot.polarplot_dir([0, 90, 180, 270], [0, 1, 0, 0],
                                         showmeanvector=1, showdircircularvariance=1, ax=ax)
        self.assertIs(h.axes, ax)
        np.testing.assert_allclose(outputs['h_meanvector'].get_xdata(), [np.pi / 2, np.pi / 2])
        np.testing.assert_allclose(outputs['h_meanvector'].get_ydata(), [0, 1])
        np.testing.assert_allclose(outputs['h_circularvariance'].get_ydata(), [0, 1])


class TestPolarplotOri(unittest.TestCase):
    def tearDown(self):
        plt.close('all')

    def test_outputs(self):
        angles = np.array([0, 45, 90, 135])
        responses = np.array([0, 10, 0, 0])
        h, outputs = oplot.polarplot_ori(angles, responses)
        self.assertAlmostEqual(outputs['meanvector'], 10j)
        self.assertAlmostEqual(outputs['vectormag'], 10)
        self.assertAlmostEqual(outputs['vectorpref'], 45)
        self.assertAlmostEqual(outputs['circularvariance'], 0)
        # orientations are drawn at twice their angle
        np.testing.assert_allclose(h.get_xdata()[:-1], np.deg2rad(2 * angles))
        self.assertEqual([t.get_text() for t in h.axes.get_xticklabels()],
                         ['%g\N{DEGREE SIGN}' % d for d in np.arange(0, 180, 22.5)])

    def test_optional_vectors(self):
        h, outputs = oplot.polarplot_ori([0, 45, 90, 135], [0, 10, 0, 0],
                                         showmeanvector=1, showcircularvariance=1)
        np.testing.assert_allclose(outputs['h_meanvector'].get_xdata(), [np.pi / 2, np.pi / 2])
        np.testing.assert_allclose(outputs['h_meanvector'].get_ydata(), [0, 10])
        np.testing.assert_allclose(outputs['h_circularvariance'].get_ydata(), [0, 1])

    def test_non_polar_axes_rejected(self):
        fig, ax = plt.subplots()
        with self.assertRaises(ValueError):
            oplot.polarplot_ori([0, 90], [1, 2], ax=ax)


if __name__ == '__main__':
    unittest.main()
