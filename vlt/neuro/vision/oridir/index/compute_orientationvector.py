import numpy as np


def compute_orientationvector(angles, rates):
    """
    vlt.neuro.vision.oridir.index.compute_orientationvector

    VECTOR = vlt.neuro.vision.oridir.index.compute_orientationvector(ANGLES, RATES)

    Takes ANGLES in degrees and returns the orientation vector (a complex number):

    vector = (rates*transpose(exp(sqrt(-1)*2*mod(angles*pi/180,pi))))/N

    The vector is normalized by a factor of N, which is 2 if the angles
    go all the way around the clock (that is, they sample from 0 to 360)
    as opposed to from 0 to 180 (N = 1).

    RATES may be a vector, or a matrix with one row per trial and one column
    per angle (the result then has one entry per row).

    no interpolation done
    """
    angles = np.asarray(angles, dtype=float).flatten()
    rates = np.asarray(rates, dtype=float)

    if np.max(angles) > 180:
        N = 2
    else:
        N = 1

    vector = np.dot(rates, np.exp(1j * 2 * np.mod(angles * np.pi / 180, np.pi))) / N

    if np.ndim(vector) == 0:
        return complex(vector)
    return vector
