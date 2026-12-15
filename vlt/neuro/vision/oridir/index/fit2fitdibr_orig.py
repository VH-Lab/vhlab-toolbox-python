from .fit2fitdibr import fit2fitdibr


def fit2fitdibr_orig(fitparams, blank):
    """
    vlt.neuro.vision.oridir.index.fit2fitdibr_orig - Direction index from double gaussian fit (blank rectified)

    DSI = vlt.neuro.vision.oridir.index.fit2fitdibr_orig(FITPARAMS, BLANKRESP)

    The MATLAB file has no help text; its code is the same calculation as
    vlt.neuro.vision.oridir.index.fit2fitdibr with two inputs:

      DSI = (Rpref - Rnull) / (Rpref - min(Rnull, BLANKRESP))

    See vlt.neuro.vision.oridir.index.fit2fitdibr for the description of FITPARAMS.
    """
    return fit2fitdibr(fitparams, blank)
