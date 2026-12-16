import numpy as np
from vlt.math.angdiffwrapsign import angdiffwrapsign
from vlt.math.deg2rad import deg2rad
from vlt.math.rad2deg import rad2deg


def _circ_mean(alpha):
    # mean direction of angles in radians (CircStat toolbox circ_mean, unweighted)
    return np.angle(np.sum(np.exp(1j * alpha)))


def _circ_std(alpha):
    # angular deviation (first output of CircStat toolbox circ_std, unweighted):
    #   s = sqrt(2*(1-r)), r the mean resultant vector length
    r = np.abs(np.sum(np.exp(1j * alpha))) / alpha.size
    return np.sqrt(2 * (1 - r))


def rotated_oripref_stats(ori_pref, reference_angle):
    """
    ROTATED_ORIPREF_STATS - compute mean and dispersion of a set of orientation angle preferences with respect to a reference angle

    MEANANGLE, DISPERSION = vlt.neuro.vision.oridir.rotated_oripref_stats(ORI_PREF, REFERENCE_ANGLE)

    Given a vector of ORI_PREF values (can be in 0..360 but will be converted to 0..180 with MOD)
    and a REFERENCE_ANGLE that defines '0' (can be in 0..360 but will be converted to 0..180 with MOD)
    returns the mean angle MEANANGLE and the DISPERSION.

    This port follows the MATLAB code line for line, including two things a
    reader of the MATLAB help would not expect:
      1) MEANANGLE is the circular mean of the rotated preferences themselves
         (in -90..90), not of the doubled angles.
      2) DISPERSION is the angular deviation sqrt(2*(1-r)) of the doubled
         angles (the first output of the CircStat function circ_std),
         converted from radians to degrees; it is not the circular variance.

    The MATLAB function calls circ_mean and circ_std from the third-party
    CircStat toolbox, which is not part of vlt; their unweighted formulas are
    reproduced inside this module.
    """
    ori_pref = np.mod(np.asarray(ori_pref, dtype=float).flatten(), 180)  # go to 0..180 to get out of direction space
    ref_angle = np.mod(reference_angle, 180)  # make sure in orientation space

    ori_pref_rotated = np.atleast_1d(angdiffwrapsign(ori_pref - ref_angle, 180))

    ori_pref2 = 2 * ori_pref_rotated  # now stretch ori space to 0..360, doubled orientation space

    mu = _circ_mean(deg2rad(ori_pref_rotated))

    meanangle = float(rad2deg(mu))

    dispersion = float(rad2deg(max(_circ_std(deg2rad(ori_pref2)), 0)))  # deal with round-off

    return meanangle, dispersion
