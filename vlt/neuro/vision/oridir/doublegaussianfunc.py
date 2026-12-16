import numpy as np
from vlt.math.angdiff import angdiff


def doublegaussianfunc(angles, parameters):
    """
    vlt.neuro.vision.oridir.doublegaussianfunc - compute responses for double gaussian fit

    R = vlt.neuro.vision.oridir.doublegaussianfunc(ANGLES, PARAMETERS)

    Given ANGLES in degrees, and PARAMETERS = [Rsp Rp Rn Op sig]

    compute R = Rsp+Rp*exp(-vlt.math.angdiff(Op-angles)^2/(2*sig^2))+Rn*exp(-vlt.math.angdiff(180+Op-angles)^2/(2*sig^2))

    Note the parameter order ([Rsp Rp Rn Op sig]), which differs from the order
    used by vlt.fit.otfit_carandini ([Rsp Rp Op sig Rn]).
    """
    angles = np.asarray(angles, dtype=float)
    Rsp, Rp, Rn, Op, sig = [float(p) for p in np.asarray(parameters, dtype=float).flatten()[0:5]]

    r = (Rsp + Rp * np.exp(-np.asarray(angdiff(Op - angles)) ** 2 / (2 * sig ** 2))
         + Rn * np.exp(-np.asarray(angdiff(180 + Op - angles)) ** 2 / (2 * sig ** 2)))

    if r.ndim == 0:
        return float(r)
    return r
