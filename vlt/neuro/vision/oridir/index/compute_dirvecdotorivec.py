import numpy as np


def compute_dirvecdotorivec(angles, rates):
    """
    COMPUTE_DIRVECDOTORIVEC - Direction index based on dot product with computed orientation vector

    DI = vlt.neuro.vision.oridir.index.compute_dirvecdotorivec(ANGLES, RATES)

    Takes ANGLES in degrees, and RATES is the response to each angle.

    DI is a modified vector index; the function first finds the empirical
    orientation vector and then computes dot product of direction vector with
    unit orentation vector. (As in the MATLAB code, the value returned is the
    square root of the absolute value of that dot product.)
    """
    angles = np.asarray(angles, dtype=float).flatten()
    rates = np.asarray(rates, dtype=float).flatten()

    ot_vec = np.dot(rates, np.exp(1j * 2 * np.mod(angles * np.pi / 180, np.pi)))

    # this is the unit orientation vector
    ot_vec = np.exp(1j * np.angle(ot_vec) / 2)

    with np.errstate(divide='ignore', invalid='ignore'):
        dir_vec = np.dot(rates / np.sum(np.abs(rates)), np.exp(1j * np.mod(angles * np.pi / 180, 2 * np.pi)))

    di = np.sqrt(np.abs(np.real(ot_vec) * np.real(dir_vec) + np.imag(ot_vec) * np.imag(dir_vec)))

    return float(di)
