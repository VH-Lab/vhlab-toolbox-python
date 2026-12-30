import numpy as np

from vlt.image.stack2tile import stack2tile


def test_tiles():
    stack = np.ones((3, 4, 5)) * np.arange(1, 6)
    tiles, coords = stack2tile(stack, 2, 2)
    assert len(tiles) == 2
    np.testing.assert_array_equal(tiles[0][::3, ::4], [[1, 2], [3, 4]])
    np.testing.assert_array_equal(tiles[1][::3, ::4], [[5, 0], [0, 0]])
    np.testing.assert_array_equal(coords[[1, 2, 4]], [[0, 0, 2, 4, 7], [0, 3, 5, 0, 3], [1, 0, 2, 0, 3]])


def test_single_image():
    tiles, _ = stack2tile(np.eye(2), 1, 1)
    np.testing.assert_array_equal(tiles[0], np.eye(2))
