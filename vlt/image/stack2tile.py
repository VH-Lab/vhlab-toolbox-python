import numpy as np


def stack2tile(im_in, m, n):
    """
    vlt.image.stack2tile - write a 3D stack of images to a 2D tiled image set

    im_out, stack_coords_in_tile = vlt.image.stack2tile(im_in, m, n)

    Takes a stack of images of size X x Y x Z and creates a list of tiled
    images. The Z planes are distributed from left to right and then top to
    bottom, in M rows and N columns. If there are more than M*N planes, more
    tiled images are made. The part of the last image that is not covered is 0.

    STACK_COORDS_IN_TILE has one row for each plane, with the tile number and
    the coordinates x_top, x_bottom, y_left, y_right of the plane in it. All
    are 0-based indexes, one less than MATLAB's, and x_bottom and y_right are
    the last row and column of the plane (not one past them).
    """
    im_in = np.asarray(im_in)
    if im_in.ndim == 2:
        im_in = im_in[:, :, np.newaxis]
    x, y, z = im_in.shape

    im_out = []
    stack_coords_in_tile = np.zeros((z, 5), dtype=int)
    for plane in range(z):
        tile, position = divmod(plane, m * n)
        if position == 0:
            im_out.append(np.zeros((m * x, n * y)))
        r, c = divmod(position, n)
        im_out[tile][r * x:(r + 1) * x, c * y:(c + 1) * y] = im_in[:, :, plane]
        stack_coords_in_tile[plane] = [tile, r * x, (r + 1) * x - 1, c * y, (c + 1) * y - 1]
    return im_out, stack_coords_in_tile
