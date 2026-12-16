import numpy as np


def bandwidth(low, high):
    """
    BANDWIDTH - calculate the bandwidth between two frequencies

    BW = vlt.math.bandwidth(LOW, HIGH)

    Calculates bandwidth as log2(HIGH/LOW).

    If LOW is NaN or +/-Inf, BW is Inf;
    If HIGH is NaN or +/-Inf, BW is Inf.
    Otherwise, BW is log2(HIGH/LOW).
    """
    if np.isnan(low) or np.isinf(low):
        bw = np.inf
    elif np.isnan(high) or np.isinf(high):
        bw = np.inf
    else:
        with np.errstate(divide='ignore', invalid='ignore'):
            bw = float(np.log2(np.float64(high) / np.float64(low)))
    return bw
