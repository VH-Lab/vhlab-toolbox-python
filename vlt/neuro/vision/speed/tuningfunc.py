import numpy as np


def tuningfunc(SF, TF, P):
    """
    vlt.neuro.vision.speed.tuningfunc - produce responses given a speed tuning function

    R = vlt.neuro.vision.speed.tuningfunc(SF, TF, P)

    Produce the responses at given spatial (SF) and temporal (TF) frequencies
    given parameters for a speed tuning curve. SF and TF are arrays with the
    same number of elements; R has the shape of SF.

    P is an array with parameters:
    A         | Peak response of the neuron
    zeta      | Skew of the temporal frequency tuning curve
    xi        | Speed parameter
    sigma_sf  | Tuning width of the neuron for spatial frequency
    sigma_tf  | Tuning width of the neuron for temporal frequency
    sf0       | Preferred spatial frequency averaged across temporal frequencies
    tf0       | Preferred temporal frequency averaged across spatial frequencies

    Logarithms are base 10, as in Priebe et al. 2006. In MATLAB, this function
    used natural logarithms before December 2026. A curve of that version is
    the same curve here with sigma_sf and sigma_tf divided by log(10).

    See: Priebe et al. 2006
    """
    SF = np.asarray(SF, dtype=float)
    TF = np.asarray(TF, dtype=float).reshape(SF.shape)
    A, zeta, xi, sigma_sf, sigma_tf, sf0, tf0 = np.asarray(P, dtype=float).flatten()[0:7]

    # as in MATLAB, 1/0 is Inf (so a zeta of 0 is allowed) and log10(0) is -Inf
    with np.errstate(divide='ignore', invalid='ignore', over='ignore'):
        logsf = np.log10(SF) - np.log10(sf0)
        logtf = np.log10(TF) - (xi * logsf + np.log10(tf0))
        R = A * np.exp(-logsf ** 2 / (2 * sigma_sf ** 2)) * (
            np.exp(-logtf ** 2 / (2 * (sigma_tf + zeta * logtf) ** 2)) - np.exp(-1 / np.float64(zeta) ** 2))

    if R.ndim == 0:
        return float(R)
    return R
