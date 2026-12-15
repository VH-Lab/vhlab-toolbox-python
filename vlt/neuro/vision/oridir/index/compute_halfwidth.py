import numpy as np
from vlt.data.findclosest import findclosest


def compute_halfwidth(x, y):
    """
    COMPUTE_HALFWIDTH

    LOW, MAX, HIGH = vlt.neuro.vision.oridir.index.compute_halfwidth(X, Y)

    interpolates function linearly (splines goes strange for small points)
    and returns MAX, the x position where function attains its maximum value,
    LOW < MAX,  where function attains half its maximum
    HIGH > MAX, where function attains half its maximum
    returns NaN for LOW or/and HIGH, when function does not come below the point

    If X has fewer than 500 points, the function is interpolated at 501 evenly
    spaced points between X[0] and X[-1]; otherwise X is used as is. LOW and
    HIGH are the interpolation points whose values are closest to half the
    maximum, so they are accurate to about one interpolation step.

    note: crude routine, consider taking log x first
    """
    x = np.asarray(x, dtype=float).flatten()
    y = np.asarray(y, dtype=float).flatten()

    if len(x) < 500:
        finex = np.linspace(x[0], x[-1], 501)  # MATLAB: x(1):step:x(end) with step=(x(end)-x(1))/500
    else:
        finex = x

    order = np.argsort(x, kind='stable')
    intfunction = np.interp(finex, x[order], y[order], left=np.nan, right=np.nan)

    maxv = int(np.nanargmax(intfunction))
    maxvalue = intfunction[maxv]
    halfheight = maxvalue / 2

    if np.nanmin(intfunction[0:maxv + 1] - halfheight) > 0:
        # never below halfline
        low = np.nan
    else:
        i, _ = findclosest(intfunction[0:maxv + 1], halfheight)
        low = float(finex[i])

    if np.nanmin(intfunction[maxv:] - halfheight) > 0:
        # never below halfline
        high = np.nan
    else:
        i, _ = findclosest(intfunction[maxv:], halfheight)
        high = float(finex[i + maxv])

    return low, float(finex[maxv]), high
