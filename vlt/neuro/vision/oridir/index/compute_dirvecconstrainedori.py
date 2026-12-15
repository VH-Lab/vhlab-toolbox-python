import numpy as np
from vlt.math.deg2rad import deg2rad
from vlt.math.rad2deg import rad2deg


def compute_dirvecconstrainedori(angles, rates):
    """
    COMPUTE_DIRVECCONSTRAINEDORI - Computes direction vector constrained by orientation (DVCO)

    DI, PREF, DV = vlt.neuro.vision.oridir.index.compute_dirvecconstrainedori(ANGLES, RATES)

    ANGLES (in degrees) and RATES are vectors of the same length.

    The unit orientation vector is found first. Direction space is then cut in
    half along the axis orthogonal to the preferred orientation, and the
    responses on each side are summed (R_oneway, R_otherway).

    DI is (max(R_oneway,R_otherway)-min(R_oneway,R_otherway))/max(R_oneway,R_otherway)
    PREF is the preferred direction in degrees (the orientation vector angle or
        that angle plus 180, whichever side has the larger summed response)
    DV is the complex number DI*exp(i*PREF)
    """
    angles = np.asarray(angles, dtype=float).flatten()
    rates = np.asarray(rates, dtype=float).flatten()

    # Step 1 - find unit orientation vector
    ot_vec = np.dot(rates, np.exp(1j * 2 * np.mod(deg2rad(angles), np.pi)))
    ot_vec = np.exp(1j * np.angle(ot_vec) / 2)
    ot_angle = np.mod(rad2deg(np.angle(ot_vec)), 360)

    # Step 2 - rotate direction so that the preferred orientation is 90 degrees;
    #   find the angles to include in each way
    angles_rotated = np.mod(90 + angles - ot_angle, 360)
    angles_oneway = angles_rotated < 180
    angles_otherway = angles_rotated >= 180

    if 0 != (np.sum(angles_oneway) + np.sum(angles_otherway) - len(angles_rotated)):
        # MATLAB drops to the keyboard here; this can only happen with NaN angles
        raise ValueError('vlt.neuro.vision.oridir.index.compute_dirvecconstrainedori error: '
                         'we did not divide direction space evenly.')

    # Step 3 - calculate the direction index
    R_oneway = np.sum(rates * angles_oneway)
    R_otherway = np.sum(rates * angles_otherway)

    with np.errstate(divide='ignore', invalid='ignore'):
        di = float((np.float64(max(R_oneway, R_otherway)) - min(R_oneway, R_otherway)) / max(R_oneway, R_otherway))

    if R_otherway > R_oneway:
        pref = float(np.mod(ot_angle + 180, 360))
    else:
        pref = float(ot_angle)

    dv = complex(di * np.exp(1j * deg2rad(pref)))

    return di, pref, dv
