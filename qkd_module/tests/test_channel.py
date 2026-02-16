import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from core.channel import QuantumChannel


def test_noise_application():
    channel = QuantumChannel(noise_probability=1.0, eve_present=False)
    flipped = channel.apply_noise(0)
    assert flipped == 1
