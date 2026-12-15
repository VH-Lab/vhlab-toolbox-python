import numpy as np
from vlt.math.angdiff import angdiff
from vlt.data.findclosest import findclosest


def _fitcurve360(fitparams):
    """Evaluate the double gaussian [Rsp Rp Op sigma Rn] at angles 0..359.

    Shared by fit2fitdibr, fit2fitdibr_orig and fit2fitdr_angle, whose MATLAB
    originals each repeat these lines.
    """
    fitparams = np.asarray(fitparams, dtype=float).flatten()
    angs = np.arange(360)
    R = (fitparams[0]
         + fitparams[1] * np.exp(-angdiff(fitparams[2] - angs) ** 2 / (2 * fitparams[3] ** 2))
         + fitparams[4] * np.exp(-angdiff(fitparams[2] + 180 - angs) ** 2 / (2 * fitparams[3] ** 2)))
    return angs, R


def _prepare_fit_response(R):
    """Return a 2xN array [angles; responses]; a single row gets angles 0..N-1 (0..359)."""
    R = np.asarray(R, dtype=float)
    if R.ndim == 1:
        R = R[np.newaxis, :]
    if R.shape[0] == 1:
        R = np.vstack([np.arange(360), R])
    return R


def _fit_response_indexes(R):
    """Port of the index lines shared by fit2pref, fit2null and fit2orth.

    MATLAB: [mx,Ot] = max(R(2,:)); OtPi = vlt.data.findclosest(R(1,:),Ot); ...

    Ot is the (1-based) INDEX of the largest response, and MATLAB then uses
    that number as if it were an angle. For angles 0:359 the index is the
    angle plus one, so the locations found are one degree beyond the intended
    ones. That behavior is reproduced here.

    Returns 0-based indexes (Ot0, OtNi, OtO1i, OtO2i).
    """
    Ot0 = int(np.nanargmax(R[1, :]))
    Ot = Ot0 + 1  # the MATLAB 1-based index, used as an angle below
    OtNi, _ = findclosest(R[0, :], np.mod(Ot + 180, 360))
    OtO1i, _ = findclosest(R[0, :], np.mod(Ot + 90, 360))
    OtO2i, _ = findclosest(R[0, :], np.mod(Ot - 90, 360))
    return Ot0, int(OtNi), int(OtO1i), int(OtO2i)
