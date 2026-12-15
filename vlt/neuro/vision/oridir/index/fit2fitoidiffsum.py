from vlt.neuro.vision.oridir.index._fit2fit_common import _peak_and_indexes, _divide


def fit2fitoidiffsum(R, blank=None):
    """
    FIT2FITOIDIFFSUM - orientation selectivity index (OSI) from a double gaussian fit

    OSI = (Rpref - Rorth) / (Rpref + Rorth), where Rpref is the sum of the
    responses to the preferred direction and its opposite, and Rorth is the
    sum of the responses to the two orthogonal directions.

    R is a 2-row array. The first row is the directions that were evaluated
    by the fit (0..359 in 1 degree steps is the most common), and the second
    row is the response of the fit for each direction.

    The second input argument, BLANK, is not used; it is kept for
    compatibility with the MATLAB function.

    This matches vlt.neuro.vision.oridir.index.fit2fitoidiffsum of
    vhlab-toolbox-matlab exactly, including that the preferred direction is
    taken to be the INDEX (counting from 1) of the largest response, read as
    an angle. With directions 0..359 this is 1 degree past the peak. With a
    coarser set of directions it is not the peak; use a fit evaluated in
    1 degree steps. A zero denominator gives Inf, -Inf or NaN, as in MATLAB.
    """
    r, (p, n, o1, o2) = _peak_and_indexes(R, [0, 180, 90, -90])
    return _divide(r[p] + r[n] - r[o1] - r[o2], r[p] + r[n] + r[o1] + r[o2])
