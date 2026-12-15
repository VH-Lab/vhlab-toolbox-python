import numpy as np


def osi2oriparams(osi, op=0, sigma=20, rp=10, rn=10, rsp=0):
    """
    OSI2ORIPARAMS - Given an OSI, generate double gaussian parameters that has that osi index

    RSP, RP, OP, SIGMA, RN = vlt.neuro.vision.oridir.osi2oriparams(OSI, ...)

    Given a requested OSI index value, where OSI is defined as
      (RESPONSE(PREFERRED) - RESPONSE(ORTHOGONAL))/RESPONSE(PREFERRED)
    this function generates a set of double gaussian parameters that satisfies
    the OSI.

    By default, OP is 0, SIGMA is 20, RP and RN are 10, unless OSI==0, in which
    case RP and RN are 0 and RSP is 10.

    One can pass keyword arguments to modify the SIGMA, OP, RP and RN
    parameters of the double gaussian, for example:
      RSP, RP, OP, SIGMA, RN = vlt.neuro.vision.oridir.osi2oriparams(OSI, sigma=40)
    (RSP is accepted, as in MATLAB, but is always recomputed.)

    See also: vlt.fit.otfit_carandini
    """
    extra_gaussian_1 = np.exp(-(180 ** 2) / (2 * sigma ** 2))
    extra_gaussian_2 = np.exp(-(90 ** 2) / (2 * sigma ** 2))

    if osi == 0:
        rp = 0
        rn = 0
        rsp = 10
    else:
        rsp = ((1 - osi) * (rp + rn * extra_gaussian_1) - (rp + rn) * extra_gaussian_2) / osi

    return rsp, rp, op, sigma, rn
