import numpy as np


def dirspace2orispace(angles, responses):
    """
    DIRSPACE2ORISPACE - Converts direction responses to orientation responses

    ANGLES_ORI, RESPONSES_ORI = vlt.neuro.vision.oridir.dirspace2orispace(ANGLES, RESPONSES)

    Converts direction responses and angles of stimulation into orientation space.

    Each angle in ANGLES that goes around the clock in direction space (ranging
    from 0 to 360 degrees) is converted to an orientation ranging from 0 to 180
    degrees and returned in ANGLES_ORI (a sorted 1-D array of the unique
    orientations).

    RESPONSES_ORI[A, R] is a matrix of all RESPONSES R that map to the
    orientation A. In the event that there are not an equal number of responses
    to each orientation, extra entries in the matrix will be NaN.
    """
    angles = np.asarray(angles, dtype=float).flatten()
    responses = np.asarray(responses, dtype=float).flatten()

    angles_ori = np.unique(np.mod(angles, 180))

    responses_ori_cell = [[] for _ in range(len(angles_ori))]

    for i in range(len(responses)):
        corresponding_angle_index = np.flatnonzero(angles_ori == np.mod(angles[i], 180))[0]
        responses_ori_cell[corresponding_angle_index].append(responses[i])

    maxentries = max([len(x) for x in responses_ori_cell]) if len(responses) > 0 else 0

    responses_ori = np.full((len(angles_ori), maxentries), np.nan)
    for i in range(len(angles_ori)):
        responses_ori[i, 0:len(responses_ori_cell[i])] = responses_ori_cell[i]

    return angles_ori, responses_ori
