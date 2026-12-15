import numpy as np
from vlt.fit.naka_rushton_func import naka_rushton_func


def contrastfit2sensitivity(nkparameters, criterion):
    """
    CONTRASTFIT2SENSITIVITY - Compute contrast sensitivity

    S, C_CRITERION = vlt.neuro.vision.contrast.indexes.contrastfit2sensitivity(NKPARAMETERS, CRITERION)

    Given Naka-Rushton fit parameters (either [Rm C50], [Rm C50 N], or [Rm C50 N S])
    computes the first contrast C_CRITERION where the response exceeds CRITERION.
    The sensitivity S = 1/C_CRITERION is also computed.

    The fit is examined at contrasts 0, 0.0001, ..., 1.

    If there is no response that exceeds the criterion, then the sensitivity S is 0
    and the C_CRITERION is Inf. If the criterion is met at 0 contrast, C_CRITERION
    is 0 and S is Inf.

    Example:
      rm = 10
      c50 = 0.3
      s, c_criterion = vlt.neuro.vision.contrast.indexes.contrastfit2sensitivity([rm, c50], 2)
    """
    cfit = np.arange(10001) / 10000  # high resolution view

    nkparameters = np.asarray(nkparameters, dtype=float).flatten()

    rm = nkparameters[0]
    c50 = nkparameters[1]
    n = 1
    s = 1

    if nkparameters.size > 2:
        n = nkparameters[2]

    if nkparameters.size > 3:
        s = nkparameters[3]

    r = rm * naka_rushton_func(cfit, c50, n, s)

    with np.errstate(invalid='ignore'):
        index = np.flatnonzero(r >= criterion)

    if index.size == 0:
        c_criterion = np.inf
    else:
        c_criterion = float(cfit[index[0]])

    if c_criterion == 0:
        sens = np.inf
    else:
        sens = 1 / c_criterion

    return sens, c_criterion
