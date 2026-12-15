import numpy as np
from vlt.math.deg2rad import deg2rad
from vlt.math.rad2deg import rad2deg
from vlt.neuro.vision.oridir.index.compute_circularvariance import compute_circularvariance
from ._polar import _polar_axes, _decorate


def polarplot_ori(angles, responses, showmeanvector=0, showcircularvariance=0, style='compass', ax=None):
    """
    POLARPLOT_ORI - Produces a polar plot of orientation responses

    H, OUTPUTS = vlt.neuro.vision.oridir.plot.polarplot_ori(ANGLES, RESPONSES, ...)

    Produces a polar plot of orientation responses in orientation space (each
    orientation is drawn at twice its angle, so 0..180 fills the circle; the
    tick labels show the orientation). The plot handle (a matplotlib Line2D)
    is returned in H.  ANGLES should be orientation angles in degrees,
    and RESPONSES are the responses in appropriate units.

    OUTPUTS is a dict with the following fields:
       'meanvector'        :  mean orientation vector in the complex plane
       'vectormag'         :  mean vector magnitude
       'vectorpref'        :  vector preference in degrees
       'circularvariance'  :  circular variance
       'h_meanvector'      :  plot handle to the mean vector (None if not shown)
       'h_circularvariance':  plot handle to the circular variance vector (None if not shown)

    Additional keyword arguments:
    'showmeanvector'          : 0/1 show mean orientation vector (default 0)
    'showcircularvariance'    : 0/1 show circular variance vector (default 0)
                              :    (plots vector with length equal to 1-circular
                              :     variance and angle equal to orientation
                              :     preference)
    'style'                   : 'compass' or 'cartesian', default 'compass'
                              :    compass: 0 degrees is up, angles increase clockwise
                              :    cartesian: 0 degrees is right, angles increase
                              :      counterclockwise
    'ax'                      : (Python only) the matplotlib polar axes to draw in.
                              :    Default: the current axes if it is polar,
                              :    otherwise a new polar axes.

    Python / MATLAB notes: MATLAB draws with the third-party function MMPOLAR;
    this port draws with matplotlib, so the picture is equivalent but not
    identical. As in MATLAB, 'meanvector' is the SUM of the response vectors
    (it is not divided by the number of angles or by the summed response).

    See also: vlt.neuro.vision.oridir.dirspace2orispace, vlt.neuro.vision.oridir.plot.polarplot_dir
    """
    angles = np.asarray(angles, dtype=float).flatten()
    responses = np.asarray(responses, dtype=float).flatten()

    ax = _polar_axes(ax, style)

    idx = np.concatenate([np.arange(len(angles)), [0]])  # connects the last point to the first
    hh, = ax.plot(2 * deg2rad(angles[idx]), responses[idx], 'k-o')

    outputs = {}
    outputs['meanvector'] = complex(np.sum(responses * np.exp(1j * 2 * np.mod(deg2rad(angles), np.pi))))
    outputs['vectormag'] = abs(outputs['meanvector'])
    outputs['vectorpref'] = float(rad2deg(np.mod(np.angle(outputs['meanvector']) / 2, np.pi)))
    outputs['circularvariance'] = compute_circularvariance(angles, responses)
    outputs['h_meanvector'] = None
    outputs['h_circularvariance'] = None

    if showmeanvector:
        outputs['h_meanvector'], = ax.plot(2 * deg2rad(outputs['vectorpref']) * np.array([1, 1]),
                                           [0, outputs['vectormag']], 'b-^')

    if showcircularvariance:
        outputs['h_circularvariance'], = ax.plot(2 * deg2rad(outputs['vectorpref']) * np.array([1, 1]),
                                                 [0, 1 - outputs['circularvariance']], 'g-s')

    _decorate(ax, 2)

    return hh, outputs
