import numpy as np


def stepfunc(t, steps, ti, outofbounds=np.nan):
    """
    vlt.math.stepfunc - evaluate a discrete step function at many times

    Si, inds = vlt.math.stepfunc(t, steps, ti, outofbounds=nan)

    Returns the value of a step function that takes the value steps[i] between
    the times t[i] and t[i+1]. steps[-1] is assumed to be true between t[-1]
    and t[-1] + mean(diff(t)).

    STEPS can have many rows; each row is one step function, and Si has the
    same number of rows. The columns of Si correspond to TI. Si always has two
    dimensions, as in MATLAB, so a vector STEPS gives an Si with one row.

    Where TI is out of bounds, Si is OUTOFBOUNDS and INDS is NaN. INDS is the
    0-based index of the step at each time, one less than MATLAB's; it is an
    array of floats, because it can hold NaN.

    Example:
        >>> Si, inds = stepfunc([0, 0.1, 0.2], [5, 6, 7], [0, 0.05, 0.25, 9])
        >>> Si
        array([[ 5.,  5.,  7., nan]])
        >>> inds
        array([ 0.,  0.,  2., nan])
    """
    t = np.asarray(t, dtype=float).ravel()
    ti = np.asarray(ti, dtype=float).ravel()
    steps = np.atleast_2d(np.asarray(steps, dtype=float))

    # with a single time MATLAB's mean(diff(t)) is NaN, and all is out of bounds
    if t.size < 2:
        inds = np.full(ti.size, np.nan)
    else:
        if np.any(np.diff(t) <= 0):
            raise ValueError('The times t must increase.')
        edges = np.append(t, t[-1] + np.mean(np.diff(t)))
        inds = np.trunc(np.interp(ti, edges, np.arange(edges.size), left=np.nan, right=np.nan))
        inds[inds >= steps.shape[1]] = np.nan

    Si = np.full((steps.shape[0], ti.size), outofbounds, dtype=float)
    good = ~np.isnan(inds)
    Si[:, good] = steps[:, inds[good].astype(int)]
    return Si, inds
