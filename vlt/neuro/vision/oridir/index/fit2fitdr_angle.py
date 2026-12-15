import numpy as np
from vlt.data.findclosest import findclosest
from ._doublegaussian360 import _fitcurve360


def fit2fitdr_angle(fitparams, blank, theangle):
    """
    vlt.neuro.vision.oridir.index.fit2fitdr_angle - Direction ratio (fraction of response in certain direction) from double gaussian fit

    TDR = vlt.neuro.vision.oridir.index.fit2fitdr_angle(FITPARAMS, BLANKRESP, THEANGLE)

    Computes the "direction ratio", or the fraction of the total response
    that is in the given angle compared to the opposite angle.

    FITPARAMS is a 5-value vector describing a double gaussian fit to a
    direction tuning curve (FITPARAMS[0] is offset, FITPARAMS[1] is weight
    of first gaussian peak, FITPARAMS[2] is the peak tuning position,
    FITPARAMS[3] is the width (sigma) of the peaks, FITPARAMS[4] is the
    weight of the 'null' direction peak):
    Resp = -BLANK + fitparams[0]+
       fitparams[1]*exp(-vlt.math.angdiff(fitparams[2]-angs)^2/(2*fitparams[3]^2)) +
       fitparams[4]*exp(-vlt.math.angdiff(fitparams[2]+180-angs)^2/(2*fitparams[3]^2))
    with negative values of Resp set to 0.

    The formula is TDR = Resp(THEANGLE) / (Resp(THEANGLE)+Resp(THEANGLE+180))

    See also: vlt.fit.otfit_carandini, vlt.neuro.vision.oridir.index.fit2fitoi, vlt.neuro.vision.oridir.index.fit2fitdibr
    """
    angs, R = _fitcurve360(fitparams)

    OtPi, _ = findclosest(angs, theangle)
    OtNi, _ = findclosest(angs, np.mod(theangle + 180, 360))

    Rang = max(R[OtPi] - blank, 0)
    Ropp = max(R[OtNi] - blank, 0)

    with np.errstate(divide='ignore', invalid='ignore'):
        tdr = np.float64(Rang) / (Rang + Ropp)

    return float(tdr)
