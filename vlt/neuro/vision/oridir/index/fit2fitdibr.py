import numpy as np
from vlt.data.findclosest import findclosest
from ._doublegaussian360 import _fitcurve360


def fit2fitdibr(fitparams, blank, resp=None):
    """
    vlt.neuro.vision.oridir.index.fit2fitdibr - Direction index from double gaussian fit (blank rectified)

    DSI = vlt.neuro.vision.oridir.index.fit2fitdibr(FITPARAMS, BLANKRESP)

    Computes the "direction selectivity index", or the fraction of the total response
    that is in the preferred direction compared to the opposite direction.

    FITPARAMS is a 5-value vector describing a double gaussian fit to a
    direction tuning curve (FITPARAMS[0] is offset, FITPARAMS[1] is weight
    of first gaussian peak, FITPARAMS[2] is the peak tuning position,
    FITPARAMS[3] is the width (sigma) of the peaks, FITPARAMS[4] is the
    weight of the 'null' direction peak):
    Resp = fitparams[0]+
       fitparams[1]*exp(-vlt.math.angdiff(fitparams[2]-angs)^2/(2*fitparams[3]^2)) +
       fitparams[4]*exp(-vlt.math.angdiff(fitparams[2]+180-angs)^2/(2*fitparams[3]^2))

    The fit is evaluated at angs = 0..359, Rpref is taken at the angle closest
    to FITPARAMS[2] and Rnull at the angle closest to FITPARAMS[2]+180, and

      DSI = (Rpref - Rnull) / (Rpref - min(Rnull, BLANKRESP))

    A third input (RESP) is accepted, as in MATLAB, and is not used.

    See also: vlt.fit.otfit_carandini, vlt.neuro.vision.oridir.index.fit2fitoi
    """
    fitparams = np.asarray(fitparams, dtype=float).flatten()
    angs, R = _fitcurve360(fitparams)

    OtPi, _ = findclosest(angs, fitparams[2])
    OtNi, _ = findclosest(angs, np.mod(fitparams[2] + 180, 360))

    with np.errstate(divide='ignore', invalid='ignore'):
        di = (R[OtPi] - R[OtNi]) / (R[OtPi] - min(R[OtNi], blank))

    return float(di)
