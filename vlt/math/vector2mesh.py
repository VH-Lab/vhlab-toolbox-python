import numpy as np


def _uniquetol(v, tolerance):
    # MATLAB uniquetol: tolerance is relative to the largest magnitude in V
    limit = tolerance * np.max(np.abs(v)) if v.size else 0
    kept = []
    for value in np.unique(v):
        if not kept or value - kept[-1] > limit:
            kept.append(value)
    return np.array(kept)


def vector2mesh(x, y, z, tolerance=0):
    """
    vlt.math.vector2mesh - convert a mesh grid from a vector representation back to a mesh set of matrixes

    Xm, Ym, Zm, Im = vlt.math.vector2mesh(X, Y, Z, tolerance=0)

    Builds a mesh representation of two coordinate vectors X and Y. The
    outputs have one row for each unique value of Y and one column for each
    unique value of X. Zm[j, i] is the value of Z at the ith unique value of X
    and the jth unique value of Y, and Im[j, i] is its index in Z. A
    combination that is not present is NaN in all four.

    TOLERANCE is how much values of X or Y may differ and still be considered
    equal. ValueError is raised if a combination is present more than once.

    Im is a 0-based index, one less than MATLAB's. It is an array of floats,
    because it can hold NaN.
    """
    x = np.asarray(x, dtype=float).flatten()
    y = np.asarray(y, dtype=float).flatten()
    z = np.asarray(z, dtype=float).flatten()

    if tolerance == 0:
        xu, yu = np.unique(x), np.unique(y)
    else:
        xu, yu = _uniquetol(x, tolerance), _uniquetol(y, tolerance)

    Xm, Ym, Zm, Im = (np.full((yu.size, xu.size), np.nan) for _ in range(4))

    for i, xv in enumerate(xu):
        for j, yv in enumerate(yu):
            if tolerance == 0:
                index = np.flatnonzero((x == xv) & (y == yv))
            else:
                index = np.flatnonzero((np.abs(x - xv) < tolerance) & (np.abs(y - yv) < tolerance))
            if index.size > 1:
                raise ValueError(f'More than one value of x={xv} and y={yv}.')
            if index.size == 1:
                Im[j, i] = index[0]
                Xm[j, i] = xv
                Ym[j, i] = yv
                Zm[j, i] = z[index[0]]

    return Xm, Ym, Zm, Im
