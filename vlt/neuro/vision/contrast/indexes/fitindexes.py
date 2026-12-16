import numpy as np
from vlt.fit.naka_rushton_func import naka_rushton_func
from vlt.neuro.vision.contrast.naka_rushton_fit import naka_rushton_fit
from .contrastfit2c50 import contrastfit2c50
from .contrastfit2relativemaximumgain import contrastfit2relativemaximumgain
from .contrastfit2saturationindex import contrastfit2saturationindex
from .contrastfit2sensitivity import contrastfit2sensitivity


def fitindexes(respstruct, fitterms):
    """
    FITINDEXES - compute contrast fit index values from a response structure

    FI = vlt.neuro.vision.contrast.indexes.fitindexes(RESPSTRUCT, FITTERMS)

     RESPSTRUCT is a dict of response properties with fields:
    |------------------------------------------------------------------|
    | Field     | Description                                          |
    |------------------------------------------------------------------|
    | curve     |   4 x number of contrasts tested,                    |
    |           |     curve[0,:] is contrasts tested                   |
    |           |     curve[1,:] is mean response at each contrast     |
    |           |     curve[2,:] is standard deviation at each contrast|
    |           |     curve[3,:] is standard error at each contrast    |
    | ind       |   list of individual trial responses for each        |
    |           |     contrast                                         |
    | blankresp |   3 element vector of mean control response, mean    |
    |           |     control response standard deviation, and mean    |
    |           |     control response standard error.                 |
    |------------------------------------------------------------------|

    FITTERMS is the number of terms to include in the Naka-Rushton Fit
     (R = RM * C^N/(C^(N*S)+c50^(N*S)))

    |------------------------------------------------------------------|
    | FITTERMS  | Description                                          |
    |------------------------------------------------------------------|
    |    2      | Uses only RM and C50 (N and S are 1)                 |
    |    3      | Uses only RM, C50, and N (S is 1)                    |
    |    4      | Uses RM, C50, N, and S                               |
    |------------------------------------------------------------------|

    Returns a dict FI with fields:

    |------------------------------------------------------------------|
    | Field                  | Description                             |
    |------------------------------------------------------------------|
    | fit_parameters         | [RM C50 N S]  Naka Rushton fit params   |
    |                        |   N and S are left off if FITTERMS<3,4  |
    | fit                    | 2x101 matrix; first row is contrasts    |
    |                        |   0:0.01:1; second row is fit of        |
    |                        |   responses for those contrasts         |
    | r2                     | Fit r^2 value                           |
    | empirical_C50          | Empirical fit contrast that gives 50% of|
    |                        |   the maximum response of the fit       |
    |                        |   (differs from C50 of the fit; see     |
    |                        |   ...contrast.indexes.contrastfit2c50)  |
    | relative_max_gain      | Relative maximum gain (Heimel et al.    |
    |                        |   2005)                                 |
    | saturation_index       | Saturation index (only meaningful for   |
    |                        |   fits including S but provided always) |
    | sensitivity            | 10 element vector of contrast           |
    |                        |   sensitivity with criteria of          |
    |                        |   [1 ... 10] standard deviations of the |
    |                        |   control response.                     |
    |                        |   If the standard deviation of the      |
    |                        |   control response is 0, then it is     |
    |                        |   recalculated assuming the response is |
    |                        |   1 unit on one trial.                  |
    |------------------------------------------------------------------|
    """
    cfit = np.arange(101) / 100

    curve = np.asarray(respstruct['curve'], dtype=float)
    blankresp = np.asarray(respstruct['blankresp'], dtype=float).flatten()

    stddev_control = blankresp[1]

    if stddev_control == 0:
        stddev_control = np.std(np.concatenate([[1], np.zeros(np.size(respstruct['ind'][0]))]), ddof=1)

    if fitterms == 2:
        rm, c50, n, s = naka_rushton_fit(curve[0, :], curve[1, :], nargout=2)
        fit_parameters = np.array([rm, c50])
    elif fitterms == 3:
        rm, c50, n, s = naka_rushton_fit(curve[0, :], curve[1, :], nargout=3)
        fit_parameters = np.array([rm, c50, n])
    elif fitterms == 4:
        rm, c50, n, s = naka_rushton_fit(curve[0, :], curve[1, :], nargout=4)
        fit_parameters = np.array([rm, c50, n, s])
    else:
        raise ValueError('FITTERMS must be 2,3, or 4.')

    responses_fit = rm * naka_rushton_func(cfit, c50, n, s)
    responses_fit_c = rm * naka_rushton_func(curve[0, :], c50, n, s)

    fit = np.vstack([cfit, responses_fit])

    with np.errstate(divide='ignore', invalid='ignore'):
        r2 = float(1 - np.sum((responses_fit_c - curve[1, :]) ** 2)
                   / np.sum((curve[1, :] - np.mean(curve[1, :])) ** 2))

    empirical_C50 = contrastfit2c50(cfit, responses_fit)

    relative_max_gain, _ = contrastfit2relativemaximumgain(cfit, responses_fit)

    saturation_index = contrastfit2saturationindex(cfit, responses_fit)

    criterion_multipliers = np.arange(1, 11)
    sensitivity = np.zeros(criterion_multipliers.size)
    for i in range(criterion_multipliers.size):
        sensitivity[i], _ = contrastfit2sensitivity(fit_parameters, criterion_multipliers[i] * stddev_control)

    fi = {
        'fit_parameters': fit_parameters,
        'fit': fit,
        'r2': r2,
        'empirical_C50': empirical_C50,
        'relative_max_gain': relative_max_gain,
        'saturation_index': saturation_index,
        'sensitivity': sensitivity,
    }

    return fi
