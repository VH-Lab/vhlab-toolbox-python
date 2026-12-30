import numpy as np
import pytest

from vlt.math import vector2mesh


def test_round_trip():
    # the example of the MATLAB help
    X, Y = np.meshgrid(np.arange(11) / 10, np.arange(6) / 5)
    Z = np.sin(2 * np.pi * X) + np.cos(2 * np.pi * Y)
    order = np.random.default_rng(0).permutation(X.size)
    x, y, z = (m.flatten()[order] for m in (X, Y, Z))
    Xm, Ym, Zm, Im = vector2mesh(x, y, z)
    np.testing.assert_array_equal(Xm, X)
    np.testing.assert_array_equal(Ym, Y)
    np.testing.assert_array_equal(Zm, Z)
    np.testing.assert_array_equal(z[Im.astype(int)], Z)


def test_missing_combination_is_nan():
    Xm, Ym, Zm, Im = vector2mesh([1, 2, 1], [3, 3, 4], [10, 20, 30])
    np.testing.assert_array_equal(Zm, [[10, 20], [30, np.nan]])
    for m in (Xm, Ym, Im):
        assert np.isnan(m[1, 1])


def test_repeated_combination_is_an_error():
    with pytest.raises(ValueError, match='More than one value'):
        vector2mesh([1, 1], [3, 3], [10, 20])


def test_tolerance():
    _, _, Zm, _ = vector2mesh([1, 1.001, 2, 2], [3, 4, 3, 4], [1, 2, 3, 4], tolerance=0.01)
    np.testing.assert_array_equal(Zm, [[1, 3], [2, 4]])
