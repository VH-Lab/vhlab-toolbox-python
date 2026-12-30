"""Port of MATLAB vlt.unittest.neuro.vision.oridir.index.test_oridir_vectorindexes.

The vector orientation preference must be the orientation the cell prefers, in
degrees, and not the angle of the doubled-angle vector it is computed from.
Each expectation here is the known preference of a synthetic cell.
"""

import numpy as np
import pytest

from vlt.neuro.vision.oridir.index.oridir_vectorindexes import oridir_vectorindexes


def tuned_cell(angles, preferred, period):
    """A cell tuned to PREFERRED, 5 trials per angle with small fixed variation."""
    d = np.mod(angles - preferred + period / 2, period) - period / 2
    m = 1 + 10 * np.exp(-d**2 / (2 * 25**2))
    trials = m + 0.1 * np.sin(np.outer(np.arange(1, 6), np.arange(1, len(angles) + 1)))
    sd = np.std(trials, axis=0, ddof=1)
    return {
        'curve': np.vstack([angles, np.mean(trials, axis=0), sd, sd / np.sqrt(5)]),
        'ind': list(trials.T),
    }


def assert_orientation(actual, expected):
    """Compare around the circle: 179.9 and 0.1 degrees are 0.2 degrees apart."""
    assert 0 <= actual < 180
    difference = np.mod(actual - expected + 90, 180) - 90
    assert difference == pytest.approx(0, abs=1)


@pytest.mark.parametrize('preferred', [0, 10, 45, 90, 135, 170, 181, 225, 300])
def test_direction_stimuli(preferred):
    vi = oridir_vectorindexes(tuned_cell(np.arange(16) * 22.5, preferred, 360))
    assert_orientation(vi['ot_pref'], preferred)
    # this cell has one preferred direction, so the two vector measures must agree
    assert_orientation(vi['ot_pref'], vi['dir_pref'])


@pytest.mark.parametrize('preferred', [0, 10, 45, 90, 135, 170])
def test_orientation_only_stimuli(preferred):
    vi = oridir_vectorindexes(tuned_cell(np.arange(8) * 22.5, preferred, 180))
    assert_orientation(vi['ot_pref'], preferred)
