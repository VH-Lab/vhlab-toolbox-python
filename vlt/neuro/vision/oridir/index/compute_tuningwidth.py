import numpy as np
from scipy.interpolate import interp1d


def compute_tuningwidth(angles, rates):
    """
    vlt.neuro.vision.oridir.index.compute_tuningwidth
    TUNINGWIDTH = vlt.neuro.vision.oridir.index.compute_tuningwidth( ANGLES, RATES )

    Takes ANGLES in degrees

    linearly interpolates rates
    and returns the half of the distance
    between the two points sandwiching the maximum
    where the response is 1/sqrt(2) of the maximum rate.
    returns 90, when function does not come below the point

    See Ringach et al. J.Neurosci. 2002 22:5639-5651

    This matches the MATLAB function exactly. In particular, MATLAB looks
    for the half-height points in the 91 samples that end 1 degree before
    the peak and the 91 samples that start 1 degree before the peak (its
    search windows are one sample lower than the peak), and angles outside
    the range of ANGLES are not extrapolated.
    """

    angles = np.asarray(angles, dtype=float).flatten()
    rates = np.asarray(rates, dtype=float).flatten()

    # angles = [angles 360+angles 720]; rates = [rates rates rates(1)];
    ext_angles = np.concatenate([angles, angles + 360, [720]])
    ext_rates = np.concatenate([rates, rates, [rates[0]]])

    fineangles = np.arange(0, 721, 1)
    # interp1(...,'linear') gives NaN outside the range of the sample points
    f = interp1d(ext_angles, ext_rates, kind='linear', bounds_error=False, fill_value=np.nan)
    intrates = f(fineangles)

    # [maxrate,pref]=max(intrates(181:540)); pref=pref+179;
    # pref is 1 less than the 1-based index of the maximum (it is its angle),
    # but MATLAB goes on to use it as a 1-based index.
    sub = intrates[180:540]
    if np.all(np.isnan(sub)):
        return float('nan')
    sub_index = int(np.nanargmax(sub))  # 0-based
    maxrate = sub[sub_index]
    pref = sub_index + 180  # the MATLAB variable

    halfheight = maxrate / np.sqrt(2)

    if np.nanmin(intrates - halfheight) > 0:
        # never below halfline
        return 90

    def closest1(window):
        """1-based index of the first sample of WINDOW closest to halfheight."""
        d = np.abs(window - halfheight)
        if np.all(np.isnan(d)):
            return 1
        return int(np.nanargmin(d)) + 1

    # intrates(pref-90:pref), 1-based, is intrates[pref-91:pref]
    left = closest1(intrates[pref - 91:pref]) + pref - 90 - 2
    # intrates(pref:pref+90), 1-based, is intrates[pref-1:pref+90]
    right = closest1(intrates[pref - 1:pref + 90]) + pref - 2

    tuningwidth = (right - left) / 2.0
    if tuningwidth > 90:
        tuningwidth = 90
    return tuningwidth
