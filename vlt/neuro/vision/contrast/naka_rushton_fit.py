import numpy as np
from scipy.optimize import least_squares


def naka_rushton_fit(c, r, nargout=4, **kwargs):
    """
    naka_rushton_fit - Naka-Rushton fit (for contrast curves)

    RM, C50, N, S = vlt.neuro.vision.contrast.naka_rushton_fit(C, DATA, nargout=NARGOUT, ...)

    Finds the best least-squares fit to the Naka-Rushton function

      R(c) = Rm*c^n/(C50^(s*n)+c^(s*n))

    where C is contrast (0-1), Rm is the response scale, C50 is the
    half-maximum contrast, n is an exponent and s is a saturation factor.

    Python / MATLAB difference - NARGOUT. In MATLAB the number of outputs the
    caller asks for chooses the model, and Python has no such thing. The
    keyword NARGOUT plays that role here (4 values are always returned):

      nargout=2 : [RM,C50] = ...      fits R(c) = Rm*c/(C50+c);          N = 1, S = 1
      nargout=3 : [RM,C50,N] = ...    fits R(c) = Rm*c^n/(C50^n+c^n);    S = 1
      nargout=4 : [RM,C50,N,S] = ...  fits all four parameters (the default here)

    References:
      Naka_Rushton fit was first described in
      Naka, Rushton, J.Physiol. London 185: 536-555, 1966
      and used to fit contrast data of cortical cells in
      Albrecht and Hamilton, J. Neurophys. 48: 217-237, 1982
      The saturation form was described in Peirce 2007 J Vision

    This function also takes additional keyword arguments:
    |-----------------------------------------------------------------|
    | Parameter (default)       | Description                         |
    |---------------------------|-------------------------------------|
    | init_rmax (max of r)      | Initial rmax search point           |
    | min_rmax (0)              | Minimum rmax value                  |
    | max_rmax (Inf)            | Maximum rmax value                  |
    | initC50 (contrast value   | Initial C50 search point            |
    |    with response closest  |                                     |
    |    to the midpoint of the |                                     |
    |    smallest and largest   |                                     |
    |    responses)             |                                     |
    | min_c50 (low/2)           | Minimum C50 value (low is the lowest|
    |                           |    contrast tested)                 |
    | max_c50 (1)               | Maximum value of C50                |
    | init_N (1)                | Initial value for N                 |
    | min_N (0.1; 1 if          | Minimum value of N                  |
    |    nargout<3)             |                                     |
    | max_N (5; 1 if nargout<3) | Maximum value of N                  |
    | init_S (1)                | Initial value for S                 |
    | min_S (1)                 | Minumum value of S                  |
    | max_S (2.5; 1 if          | Maximum value of S                  |
    |    nargout<4)             |                                     |
    -------------------------------------------------------------------
    A parameter whose minimum equals its maximum is held at that value.

    Python / MATLAB difference - the optimizer. MATLAB uses fit() from the
    Curve Fitting Toolbox (nonlinear least squares, trust region); this port
    uses scipy.optimize.least_squares (trust region reflective) with the same
    model, bounds and starting point. The two should find the same minimum on
    well-behaved data but are not guaranteed to agree to the last digits.

    Example:
      c = np.arange(0, 1.0001, 0.05)
      rmax_in = 10; c50_in = 0.45; N_in = 1.5; s_in = 1
      r = rmax_in * vlt.fit.naka_rushton_func(c, c50_in, N_in, s_in)
      rmax, c50, N, s = vlt.neuro.vision.contrast.naka_rushton_fit(c, r)
      r_fit = rmax * vlt.fit.naka_rushton_func(c, c50, N, s)
    """
    c = np.asarray(c, dtype=float).flatten()
    r = np.asarray(r, dtype=float).flatten()

    p = {}
    p['init_rmax'] = np.max(r)
    p['min_rmax'] = 0
    p['max_rmax'] = np.inf

    rMid = ((np.max(r) - np.min(r)) / 2) + np.min(r)
    rMidIndex = int(np.argmin(np.abs(r - rMid)))
    p['initC50'] = c[rMidIndex]

    p['min_c50'] = np.min(c) / 2
    p['max_c50'] = 1
    p['init_N'] = 1
    p['min_N'] = 0.1
    p['max_N'] = 5
    p['init_S'] = 1
    p['min_S'] = 1
    p['max_S'] = 2.5

    if nargout < 3:
        p['max_N'] = 1
        p['min_N'] = 1

    if nargout < 4:
        p['min_S'] = 1
        p['max_S'] = 1

    for k, v in kwargs.items():
        if k not in p:
            raise TypeError("naka_rushton_fit got an unexpected keyword argument '%s'" % k)
        p[k] = v

    # Set search parameters
    #                        Rmax            c50           n            s
    initParams = np.array([p['init_rmax'], p['initC50'], p['init_N'], p['init_S']], dtype=float)
    minParams = np.array([p['min_rmax'], p['min_c50'], p['min_N'], p['min_S']], dtype=float)
    maxParams = np.array([p['max_rmax'], p['max_c50'], p['max_N'], p['max_S']], dtype=float)

    if np.any(minParams > maxParams):
        raise ValueError('Each minimum must be less than or equal to its maximum.')

    initParams = np.minimum(np.maximum(initParams, minParams), maxParams)

    free = minParams < maxParams  # parameters with equal bounds are held fixed
    params = initParams.copy()

    def model(x):
        full = params.copy()
        full[free] = x
        rmax, c50, n, s = full
        with np.errstate(divide='ignore', invalid='ignore'):
            return rmax * (c ** n) / (c50 ** (s * n) + c ** (s * n))

    def residuals(x):
        return model(x) - r

    if np.any(free):
        result = least_squares(residuals, initParams[free],
                               bounds=(minParams[free], maxParams[free]),
                               method='trf', xtol=1e-12, ftol=1e-12, gtol=1e-12,
                               max_nfev=4000)
        params[free] = result.x

    rm, c50, n, s = [float(v) for v in params]

    return rm, c50, n, s
