import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from post_processing.sifting import sift_key
from post_processing.parameter_estimation import parameter_estimation
from post_processing.error_correction import error_correction


def test_sifting():
    alice = [0, 1, 0]
    bob = [0, 1, 1]
    a_basis = ["+", "x", "+"]
    b_basis = ["+", "x", "x"]

    sifted_a, sifted_b = sift_key(alice, bob, a_basis, b_basis)
    assert len(sifted_a) == 2


def test_parameter_estimation():
    alice = [0, 1, 0, 1]
    bob = [0, 1, 1, 1]

    remaining_a, remaining_b, qber = parameter_estimation(alice, bob, 0.5)
    assert 0.0 <= qber <= 1.0


def test_error_correction():
    alice = [0, 1, 0]
    bob = [0, 0, 0]

    corrected = error_correction(alice, bob)
    assert corrected == [0, 0]
