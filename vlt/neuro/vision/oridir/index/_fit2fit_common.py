import numpy as np


def _peak_and_indexes(R, offsets):
    """Indexes that the MATLAB function reads, for each of OFFSETS degrees.

    As in MATLAB: ``[mx,Ot] = max(R(2,:))`` and then
    ``vlt.data.findclosest(directions, mod(Ot+offset,360))``. Note that Ot is
    the (1-based) INDEX of the largest response, and it is used as if it were
    an angle. For directions 0:359 that is the angle 1 degree past the peak;
    for a coarser set of directions it is not near the peak.

    Returns the row of responses and a list of 0-based indexes.
    """
    R = np.asarray(R, dtype=float)
    directions = R[0, :]
    responses = R[1, :]
    if np.all(np.isnan(responses)):
        Ot = 1  # MATLAB max of all NaN returns index 1
    else:
        Ot = int(np.nanargmax(responses)) + 1  # 1-based index, as in MATLAB
    indexes = []
    for offset in offsets:
        if offset == 0:
            target = Ot  # MATLAB does not apply mod to the peak itself
        else:
            target = np.mod(Ot + offset, 360)
        indexes.append(int(np.nanargmin(np.abs(directions - target))))
    return responses, indexes


def _divide(numerator, denominator):
    """Division as in MATLAB: x/0 is Inf or -Inf, and 0/0 is NaN."""
    with np.errstate(divide='ignore', invalid='ignore'):
        return float(np.divide(numerator, denominator))
