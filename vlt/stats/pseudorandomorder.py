import numpy as np


def pseudorandomorder(N, trials, rng=None):
    """
    vlt.stats.pseudorandomorder - random order where all stims are represented in each trial

    order = vlt.stats.pseudorandomorder(stims, trialreps, rng=None)

    Returns a random order of stimulus presentation for stimuli numbered 1 to
    STIMS. Each trial (of which there are TRIALREPS) has exactly 1 presentation
    of each stimulus, and no stimulus is shown twice in a row.

    RNG replaces MATLAB's global random stream: any object whose method
    random(n) returns n numbers between 0 and 1, such as a numpy Generator. It
    is called as MATLAB calls rand, with randperm(n) as the order that sorts
    rand(1,n), which is what randperm did while the generator was selected
    with rand('state',...). So a generator with the numbers of that MATLAB
    generator gives the same order.
    """
    if rng is None:
        rng = np.random.default_rng()

    def randperm(n):
        return np.argsort(rng.random(n), kind='stable')

    stims = np.arange(1, N + 1)
    order = [stims[randperm(N)]]
    if N > 1:
        # MATLAB's 0:1/(N-1):1, which is computed from both ends
        k = np.arange(N)
        step = 1 / (N - 1)
        p = np.where(k <= (N - 1) / 2, k * step, 1 - (N - 1 - k) * step)

    for _ in range(1, trials):
        if N == 1:
            order.append(stims)
            continue
        # the first of the trial: any stimulus but the last one shown
        r = float(np.ravel(rng.random(1))[0])
        others = np.delete(stims, order[-1][-1] - 1)
        first = others[np.flatnonzero((p[:-1] < r) & (p[1:] >= r))[0]]
        rest = np.delete(stims, first - 1)
        order.append(np.append(first, rest[randperm(N - 1)]))
    return np.concatenate(order)
