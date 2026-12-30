import numpy as np


def cas(x):
    """
    vlt.math.cas - cosine(x) plus sin(x)

    y = vlt.math.cas(x)

    Returns the abbreviated CAS function where cas(x) = cos(x) + sin(x).
    """
    return np.cos(x) + np.sin(x)
