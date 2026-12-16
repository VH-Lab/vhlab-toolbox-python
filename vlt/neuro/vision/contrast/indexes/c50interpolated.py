import numpy as np


def c50interpolated(contrast, responses):
    """
    C50INTERPOLATED - find the value of C50 through interpolation

    C50I = vlt.neuro.vision.contrast.indexes.c50interpolated(CONTRAST, RESPONSES)

    Given RESPONSES (N-point vector) and the corresponding stimulus
    CONTRAST values (N-point vector), return the contrast that gives
    the half maximum value via linear interpolation. (The responses are
    interpolated at contrasts 0, 0.01, ..., 1 and the first of those contrasts
    with a response of at least half the largest interpolated response is
    returned.)

    The units of CONTRAST should be between 0 and 1. If values larger than
    1 are given, then it is assumed that CONTRAST is being given in units of
    percent, and CONTRAST is divided by 100. C50I will then be returned in units
    of percent.

    Note that this interpolated C50 does not equal the C50 of a Naka-Rushton equation.
    """
    contrast = np.asarray(contrast, dtype=float)
    responses = np.asarray(responses, dtype=float)

    if contrast.size != max(contrast.shape, default=0) or contrast.size == 0:
        raise ValueError('CONTRAST input must be a vector.')
    if responses.size != max(responses.shape, default=0) or responses.size == 0:
        raise ValueError('RESPONSES input must be a vector.')

    contrast = contrast.flatten()
    responses = responses.flatten()

    units_are_percent = np.max(contrast) > 1  # are we in percent?

    if units_are_percent:
        contrast = contrast / 100  # convert to 0..1

    xx = np.arange(101) / 100
    order = np.argsort(contrast, kind='stable')
    # like MATLAB interp1, points outside the range of CONTRAST are NaN
    yy = np.interp(xx, contrast[order], responses[order], left=np.nan, right=np.nan)
    CmaxR = np.nanmax(yy)
    with np.errstate(invalid='ignore'):
        j = np.flatnonzero(yy >= CmaxR / 2)[0]
    c50i = float(xx[j])

    if units_are_percent:
        c50i = c50i * 100

    return c50i
