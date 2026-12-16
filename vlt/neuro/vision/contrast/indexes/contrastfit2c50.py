import numpy as np
from vlt.data.findclosest import findclosest


def contrastfit2c50(contrast, responses):
    """
    CONTRASTFIT2C50 - Compute Half maximum

    C50 = vlt.neuro.vision.contrast.indexes.contrastfit2c50(CONTRAST, RESPONSE)

    Given contrast in 1 percent steps in CONTRAST, this function
    computes the half maximum value that is defined as:

    value of C such that R(C50) = 0.5 * max(R)

    (after the response at 0 contrast is subtracted; the value returned is the
    first CONTRAST whose response is at least half of the largest response
    between 0 and 100% contrast.)

    Units of contrast can be percent or from 0 to 1.

    See Heimel et al. 2005 (Journal of Neurophysiology)
    """
    contrast = np.asarray(contrast, dtype=float).flatten()
    responses = np.asarray(responses, dtype=float).flatten()

    if np.max(contrast) > 90:  # units could be percent or 0-1
        hundred, _ = findclosest(contrast, 100)
    else:
        hundred, _ = findclosest(contrast, 1)

    zero, _ = findclosest(contrast, 0)

    responses = responses - responses[zero]

    Rmax = np.max(responses[zero:hundred + 1])

    with np.errstate(invalid='ignore'):
        C50index = np.flatnonzero(responses >= 0.5 * Rmax)

    if C50index.size == 0:
        return np.nan  # MATLAB returns an empty matrix

    return float(contrast[C50index[0]])
