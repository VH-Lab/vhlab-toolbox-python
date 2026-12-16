import numpy as np


def dsi2dirparams(dsi, **kwargs):
    """
    DSI2DIRPARAMS - Given a DSI, generate double gaussian parameters that has that dsi index

    RSP, RP, OP, SIGMA, RN = vlt.neuro.vision.oridir.dsi2dirparams(DSI)

    Given a requested DSI index value, where DSI is defined as
      (RESPONSE(PREFERRED) - RESPONSE(OPPOSITE))/RESPONSE(PREFERRED)
    this function generates a set of double gaussian parameters that satisfies
    the DSI.

    OP is 0, SIGMA is 40, RSP is 0, RP is 10.

    Python / MATLAB note: the MATLAB help text says that SIGMA defaults to 20
    and that SIGMA, OP and RSP can be changed with name/value pairs, but the
    MATLAB code uses SIGMA = 40 and never reads its extra arguments. This port
    follows the code: keyword arguments are accepted and ignored.

    See also: vlt.fit.otfit_carandini
    """
    op = 0
    sigma = 40
    rsp = 0
    rp = 10

    extra_rp_gaussian = 1 * np.exp(-(180 ** 2) / (2 * sigma ** 2))  # how much above Rp/Rn are preferred/opposite responses?

    rn = (dsi * (rsp + rp) - rp - rp * extra_rp_gaussian) / (-1 + extra_rp_gaussian - extra_rp_gaussian * dsi)

    return rsp, rp, op, sigma, rn
