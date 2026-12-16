from ._doublegaussian360 import _prepare_fit_response, _fit_response_indexes


def fit2null(R):
    """
    FIT2NULL - calculate the null (anti-preferred) response from a fit to direction

    NULL = vlt.neuro.vision.oridir.index.fit2null(RESPONSE)

    Given the RESPONSE of a double gaussian fit, return the response 180 degrees
    away from the location with the maximum response.  This is the null
    response or the response in the anti-preferred direction.

    RESPONSE is a 2x360 array of responses. The first row indicates the
    angles of the fit, and the second row indicates the responses.

    For backwards compatibility, if RESPONSE is a single row (or a 1-D array)
    of 360 responses, a new first row is added equal to 0..359.

    MATLAB behavior kept in this port: the MATLAB code takes the (1-based)
    index of the largest response and uses that number as if it were the
    preferred angle. For the usual angles 0..359 the index is the angle plus
    one, so the response returned is the one 1 degree beyond the intended
    location. If the first row is not 0..359 in 1 degree steps the location
    can be far from the intended one.

    See also: vlt.neuro.vision.oridir.index.fit2pref, vlt.neuro.vision.oridir.index.fit2null, vlt.neuro.vision.oridir.index.fit2orth
    """
    R = _prepare_fit_response(R)
    Ot0, OtNi, OtO1i, OtO2i = _fit_response_indexes(R)
    return float(R[1, OtNi])
