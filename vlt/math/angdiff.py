import numpy as np


def angdiff(a):
    """
    vlt.math.angdiff - Angular difference in 0..360

    D = vlt.math.angdiff(A)

    Computes the angular difference in 0..360. Answer is returned in degrees.

    Returns min(abs([A;A+360;A-360])), computed element by element.

    Examples:
        vlt.math.angdiff(0-90) == 90
        vlt.math.angdiff(10-359) == 11
        vlt.math.angdiff(10-360) == 10

    Python note: the MATLAB function always returns a row vector for vector
    input; here the output has the same shape as the input (a scalar input
    gives a scalar).

    See also: vlt.math.angdiffwrapsign
    """
    a = np.asarray(a, dtype=float)
    D = np.minimum(np.minimum(np.abs(a), np.abs(a + 360)), np.abs(a - 360))
    if D.ndim == 0:
        return float(D)
    return D
