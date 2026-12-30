import numpy as np
import pytest

from vlt.stats.pseudorandomorder import pseudorandomorder


@pytest.mark.parametrize('N', [2, 3, 50])
def test_each_trial_has_every_stimulus(N):
    order = pseudorandomorder(N, 20, np.random.default_rng(1))
    np.testing.assert_array_equal(np.sort(order.reshape(20, N)), np.tile(np.arange(1, N + 1), (20, 1)))
    assert np.all(np.diff(order) != 0)  # never the same stimulus twice in a row


def test_uses_the_numbers_as_matlab_does():
    class Numbers:
        values = [0.3, 0.1, 0.2, 0.6, 0.9, 0.4]

        def random(self, n):
            taken, self.values = self.values[:n], self.values[n:]
            return np.array(taken)

    # sort([.3 .1 .2]) is 2 3 1; then .6 picks the second of [2 3]; then
    # sort([.9 .4]) puts the rest, 1 2, in the order 2 1
    np.testing.assert_array_equal(pseudorandomorder(3, 2, Numbers()), [2, 3, 1, 3, 2, 1])


def test_one_stimulus():
    np.testing.assert_array_equal(pseudorandomorder(1, 3), [1, 1, 1])
