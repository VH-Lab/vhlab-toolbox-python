import numpy as np

from vlt.math.cas import cas


def hartley_image(s, kx, ky, M):
    """
    vlt.neuro.reverse_correlation.hartley.hartley_image - a Hartley image function

    im = vlt.neuro.reverse_correlation.hartley.hartley_image(s, kx, ky, M)

    Returns the Hartley image defined by the equation

        H(kx, ky) = s * cas(2*pi*(kx*l + ky*m)/M)

    where l and m run from 0 to M-1. l is the column of the image and m is the
    row. S can be -1 or 1.

    From Ringach et al., 1997
    """
    l, m = np.meshgrid(np.arange(M), np.arange(M))
    return s * cas(2 * np.pi * (kx * l + ky * m) / M)
