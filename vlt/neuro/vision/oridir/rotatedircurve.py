import numpy as np
from vlt.data.findclosest import findclosest


def rotatedircurve(angles, responses, pref_angle_assignment, anchor_responses=None):
    """
    ROTATEDIRCURVE - rotate a direction curve so that it's highest value is at a defined place

    NEWCURVE = vlt.neuro.vision.oridir.rotatedircurve(ANGLES, RESPONSES, PREF_ANGLE_ASSIGNMENT)

    Rotates the direction tuning curve measured at angles ANGLES and
    with responses RESPONSES so that the maximum response is at PREF_ANGLE_ASSIGNMENT.

    ANGLES are assumed to run from 0 .. 360.

    NEWCURVE is the shifted response curve that can be plotted with the existing
    ANGLES measurements.

    The function also has a form:

    NEWCURVE = vlt.neuro.vision.oridir.rotatedircurve(ANGLES, RESPONSES, PREF_ANGLE_ASSIGNMENT, ANCHOR_RESPONSES)

    That will shift the curve RESPONSES based on the responses of a different curve
    ANCHOR_RESPONSES. This is useful, for example, for shifting the surround tuning
    curve with respect to the responses of a center tuning curve.
    """
    angles = np.asarray(angles, dtype=float).flatten()
    responses = np.asarray(responses).flatten()

    if anchor_responses is None:
        anchor_responses = responses
    anchor_responses = np.asarray(anchor_responses).flatten()

    mxloc = int(np.argmax(anchor_responses))

    ind, _ = findclosest(angles, pref_angle_assignment)

    shift = int(ind) - mxloc

    n = len(responses)
    newcurve = responses[np.mod(np.arange(n) - shift, n)]

    return newcurve
