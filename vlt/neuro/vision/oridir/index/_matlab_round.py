import numpy as np


def _matlab_round(x):
    """Round to the nearest integer the way MATLAB's ROUND does.

    Exact halves are rounded away from zero (2.5 -> 3, -2.5 -> -3). numpy's
    np.round sends them to the nearest even integer (2.5 -> 2) instead. Every
    other value rounds the same in both.

    A private helper: vhlab-toolbox-matlab has no vlt function for this,
    because ROUND is built into MATLAB.
    """
    x = np.asarray(x, dtype=float)
    r = np.round(x)
    t = np.trunc(x)
    half = np.abs(x - t) == 0.5  # exact halves only; NaN and Inf are never selected
    r = np.where(half, t + np.sign(x), r)
    if r.ndim == 0:
        return float(r)
    return r
