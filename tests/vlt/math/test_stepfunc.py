import numpy as np
import pytest

from vlt.math.cas import cas
from vlt.math.stepfunc import stepfunc


def test_matlab_help_example():
    # Example 2 of the MATLAB help; the indexes are one less here
    t = np.arange(11) / 10
    Si, inds = stepfunc(t, np.arange(11), [0, 0.05, 0.9, 1.1 + 1e-9])
    np.testing.assert_array_equal(Si, [[0, 0, 9, np.nan]])
    np.testing.assert_array_equal(inds, [0, 0, 9, np.nan])


def test_last_step_lasts_one_mean_interval():
    Si, _ = stepfunc([0, 1, 3], [5, 6, 7], [-0.1, 2.9, 3, 4.4, 4.6], outofbounds=0)
    np.testing.assert_array_equal(Si, [[0, 6, 7, 7, 0]])


def test_rows_are_separate_functions():
    Si, _ = stepfunc([0, 1], [[1, 2], [3, 4]], [0.5, 1.5, 9])
    np.testing.assert_array_equal(Si, [[1, 2, np.nan], [3, 4, np.nan]])


def test_times():
    # a single time has no interval, and MATLAB returns NaN for all
    assert np.isnan(stepfunc([0], [1], [0])[0]).all()
    with pytest.raises(ValueError):
        stepfunc([0, 0], [1, 2], [0])


def test_cas():
    np.testing.assert_allclose(cas([0, np.pi / 2, np.pi]), [1, 1, -1])
