import numpy as np

from vlt.neuro.reverse_correlation.hartley.hartley_image import hartley_image


def test_hartley_image():
    np.testing.assert_allclose(hartley_image(-1, 0, 0, 4), -np.ones((4, 4)))
    # kx varies along the columns, ky along the rows
    np.testing.assert_allclose(hartley_image(1, 1, 0, 4), np.tile([1, 1, -1, -1], (4, 1)), atol=1e-12)
    np.testing.assert_allclose(hartley_image(1, 0, 1, 4), np.tile([[1], [1], [-1], [-1]], (1, 4)), atol=1e-12)


def test_images_are_orthogonal():
    a, b = hartley_image(1, 2, 3, 16), hartley_image(1, 2, -3, 16)
    assert abs(np.sum(a * b)) < 1e-9
    np.testing.assert_allclose(np.mean(a * a), 1)
