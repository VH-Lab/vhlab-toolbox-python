import numpy as np


def deg2rad(d):
    """
    vlt.math.deg2rad

    R = vlt.math.deg2rad(D)

    Converts degrees to radians.

    R = D / (180/pi)
    """
    if np.ndim(d) == 0:
        return d / (180 / np.pi)
    return np.asarray(d) / (180 / np.pi)
