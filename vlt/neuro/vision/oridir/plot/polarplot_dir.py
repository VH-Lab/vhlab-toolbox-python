import numpy as np
from vlt.math.deg2rad import deg2rad
from vlt.math.rad2deg import rad2deg
from vlt.neuro.vision.oridir.index.compute_dircircularvariance import compute_dircircularvariance
from vlt.neuro.vision.oridir.index.compute_dirvecconstrainedori import compute_dirvecconstrainedori
from ._polar import _polar_axes, _decorate


def polarplot_dir(angles, responses, showmeanvector=0, showdircircularvariance=0, style='compass', ax=None):
    """
    POLARPLOT_DIR - Produces a polar plot of direction responses

    H, OUTPUTS = vlt.neuro.vision.oridir.plot.polarplot_dir(ANGLES, RESPONSES, ...)

    Produces a polar plot of direction responses in direction space. The plot
    handle (a matplotlib Line2D) is returned in H.  ANGLES should be direction
    angles in degrees, and RESPONSES are the responses in appropriate units.

    OUTPUTS is a dict with the following fields:
    'meanvector'              :  mean direction vector in the complex plane
    'vectormag'               :  mean direction vector magnitude
    'vectorpref'              :  vector direction preference in degrees
    'dircircularvariance'     :  direction circular variance
    'dvco_di'                 :  direction index from
    'dvco_pref'               :    vlt.neuro.vision.oridir.index.compute_dirvecconstrainedori,
    'dvco_vec'                :    its preferred direction, and its vector
    'h_meanvector'            :  plot handle to the mean vector (None if not shown)
    'h_circularvariance'      :  plot handle to the dir circular variance vector (None if not shown)

    Additional keyword arguments:
    'showmeanvector'          : 0/1 show mean direction vector (default 0)
    'showdircircularvariance' : 0/1 show dir circular variance vector (default 0)
                              :    (plots vector with length equal to 1-dircircular
                              :     variance and angle equal to vector direction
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

    See also: vlt.neuro.vision.oridir.dirspace2orispace, vlt.neuro.vision.oridir.plot.polarplot_ori
    """
    angles = np.asarray(angles, dtype=float).flatten()
    responses = np.asarray(responses, dtype=float).flatten()

    ax = _polar_axes(ax, style)

    idx = np.concatenate([np.arange(len(angles)), [0]])  # connects the last point to the first
    hh, = ax.plot(deg2rad(angles[idx]), responses[idx], 'k-o')

    outputs = {}
    outputs['meanvector'] = complex(np.sum(responses * np.exp(1j * np.mod(deg2rad(angles), 2 * np.pi))))
    outputs['vectormag'] = abs(outputs['meanvector'])
    outputs['vectorpref'] = float(rad2deg(np.mod(np.angle(outputs['meanvector']), 2 * np.pi)))
    outputs['dircircularvariance'] = compute_dircircularvariance(angles, responses)
    outputs['dvco_di'], outputs['dvco_pref'], outputs['dvco_vec'] = compute_dirvecconstrainedori(angles, responses)
    outputs['h_meanvector'] = None
    outputs['h_circularvariance'] = None

    if showmeanvector:
        outputs['h_meanvector'], = ax.plot(deg2rad(outputs['vectorpref']) * np.array([1, 1]),
                                           [0, outputs['vectormag']], 'b-^')

    if showdircircularvariance:
        outputs['h_circularvariance'], = ax.plot(deg2rad(outputs['vectorpref']) * np.array([1, 1]),
                                                 [0, 1 - outputs['dircircularvariance']], 'g-s')

    _decorate(ax, 1)

    return hh, outputs
