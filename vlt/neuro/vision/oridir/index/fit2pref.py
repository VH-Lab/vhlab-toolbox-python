from ._doublegaussian360 import _prepare_fit_response, _fit_response_indexes


def fit2pref(R):
    """
    FIT2PREF - calculate the preferred response from a fit to direction

    PREF = vlt.neuro.vision.oridir.index.fit2pref(RESPONSE)

    Given the RESPONSE of a double gaussian fit, find the maximum response.
    The largest response is returned in PREF.

    RESPONSE is a 2x360 array of responses. The first row indicates the
    angles of the fit, and the second row indicates the responses.

    For backwards compatibility, if RESPONSE is a single row (or a 1-D array)
    of 360 responses, a new first row is added equal to 0..359.

    See also: vlt.neuro.vision.oridir.index.fit2pref, vlt.neuro.vision.oridir.index.fit2null, vlt.neuro.vision.oridir.index.fit2orth
    """
    R = _prepare_fit_response(R)
    Ot0, OtNi, OtO1i, OtO2i = _fit_response_indexes(R)
    return float(R[1, Ot0])
