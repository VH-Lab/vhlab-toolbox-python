import numpy as np


def angdiffwrapsign(a, wrap):
    """
    ANGDIFFWRAPSIGN - Angular difference in 0..WRAP

    D = vlt.math.angdiffwrapsign(A, WRAP)

    Similar to vlt.math.angdiffwrap except sign is preserved.

    This is a line-for-line port. The MATLAB code first adds WRAP to every
    element that is less than WRAP/2 and then subtracts WRAP from every
    element (of the result) that is greater than WRAP/2. The net effect is
    that elements in (-WRAP/2, WRAP/2] are unchanged, elements greater than
    WRAP/2 have WRAP subtracted, and elements less than or equal to -WRAP/2
    have WRAP added.
    """
    scalar = np.ndim(a) == 0
    a = np.array(a, dtype=float, ndmin=1)  # copy

    ind = a < wrap / 2
    a[ind] = a[ind] + wrap

    ind = a > wrap / 2
    a[ind] = a[ind] - wrap

    if scalar:
        return float(a[0])
    return a
