import numpy as np


def osi2oriparams2(osi, op=0, sigma=20, rp=10, rn=10, rsp=0):
    """
    OSI2ORIPARAMS2 - Given an OSI, generate double gaussian parameters that has that osi index

    RSP, RP, OP, SIGMA, RN = vlt.neuro.vision.oridir.osi2oriparams2(OSI, ...)

    Given a requested OSI index value, where OSI is defined as
      (RESPONSE(PREFERRED) - RESPONSE(ORTHOGONAL))/RESPONSE(PREFERRED)
    this function generates a set of double gaussian parameters that satisfies
    the OSI.

    By default, OP is 0, SIGMA is 20, RP and RN are equal. The response at the
    preferred direction (RSP + RP + RN*exp(-180^2/(2*SIGMA^2))) will be 10.
    RSP will be set to whatever is necessary to make the OSI be fit.

    One can pass keyword arguments to modify the SIGMA and OP parameters of
    the double gaussian, for example:
      RSP, RP, OP, SIGMA, RN = vlt.neuro.vision.oridir.osi2oriparams2(OSI, sigma=40)
    (RP, RN and RSP are accepted, as in MATLAB, but are always recomputed.)

    See also: vlt.fit.otfit_carandini
    """
    extra_gaussian_1 = np.exp(-(180 ** 2) / (2 * sigma ** 2))
    extra_gaussian_2 = np.exp(-(90 ** 2) / (2 * sigma ** 2))

    if osi == 0:
        rp = 0
        rn = 0
        rsp = 10
    else:
        rp = 10 * osi / (1 + extra_gaussian_1 - 2 * extra_gaussian_2)
        rn = rp
        rsp = 10 - rp - rn * extra_gaussian_1

    return rsp, rp, op, sigma, rn
