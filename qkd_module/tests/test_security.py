import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from security.eavesdrop_detector import detect_eavesdrop
from security.key_rate import calculate_secure_key_rate


def test_eavesdrop_detection():
    assert detect_eavesdrop(0.2) is True
    assert detect_eavesdrop(0.05) is False


def test_key_rate():
    rate = calculate_secure_key_rate(1000, 0.05)
    assert rate > 0
