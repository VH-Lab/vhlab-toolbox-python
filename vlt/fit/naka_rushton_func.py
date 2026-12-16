import numpy as np


def naka_rushton_func(c, c50, n=1, s=1):
    """
    vlt.fit.naka_rushton_func - Evaluate Naka Rushton function

    R = vlt.fit.naka_rushton_func(C, C50, N, S)

    Returns Naka Rushton function:  C^N/(C^(N*S)+c50^(N*S))

    If N is not specified, N is assumed to be 1.
    If S is not specified, S is assumed to be 1.
    If C is negative, the result is negative.
    """
    scalar = np.ndim(c) == 0
    c = np.asarray(c, dtype=float)
    with np.errstate(divide='ignore', invalid='ignore'):
        R = np.sign(c) * np.abs(c) ** n / (np.abs(c) ** (s * n) + c50 ** (s * n))
    if scalar:
        return float(R)
    return R
