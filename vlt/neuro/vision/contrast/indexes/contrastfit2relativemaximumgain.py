import numpy as np
from vlt.data.findclosest import findclosest


def contrastfit2relativemaximumgain(contrast, responses):
    """
    CONTRASTFIT2RELATIVEMAXIMUMGAIN - Compute relative maximum gain

    RMG, CVALUE = vlt.neuro.vision.contrast.indexes.contrastfit2relativemaximumgain(CONTRAST, RESPONSE)

    Given contrast in 1 percent steps in CONTRAST, this function
    computes the relative maximum gain that is defined as:

    max(dR/dC)

    where R is the response with the response at 0 contrast subtracted,
    divided by its maximum.

    Units of contrast can be percent or from 0 to 1.  If they are percent
    these units will be converted to 0-1, so that the units of dC are
    in fractions.

    CVALUE says where the maximum occurs. Python / MATLAB note: the MATLAB
    help calls CVALUE "the contrast value where the maximum occurs", but the
    MATLAB code returns the INDEX of the maximum of diff(R)./diff(C). This
    port also returns the index, 0-based: the maximum slope is between
    CONTRAST[CVALUE] and CONTRAST[CVALUE+1]. (MATLAB's value is one greater.)

    See Heimel et al. 2005 (J Neurophysiology)
    """
    contrast = np.asarray(contrast, dtype=float).flatten()
    responses = np.asarray(responses, dtype=float).flatten()

    if np.max(contrast) > 90:  # units could be percent or 0-1
        contrast = contrast / 100

    zero, _ = findclosest(contrast, 0)

    responses = responses - responses[zero]

    with np.errstate(divide='ignore', invalid='ignore'):
        responses = responses / np.max(responses)

        dR = np.diff(responses)
        dC = np.diff(contrast)

        gain = dR / dC

    if np.all(np.isnan(gain)):
        return np.nan, 0

    cvalue = int(np.nanargmax(gain))
    rmg = float(gain[cvalue])

    return rmg, cvalue
