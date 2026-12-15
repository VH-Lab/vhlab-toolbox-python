import numpy as np


def rad2deg(r):
    """
    vlt.math.rad2deg

    D = vlt.math.rad2deg(R)

    Converts radians to degrees

    D = R * 180 / pi
    """
    if np.ndim(r) == 0:
        return r * 180 / np.pi
    return np.asarray(r) * 180 / np.pi
