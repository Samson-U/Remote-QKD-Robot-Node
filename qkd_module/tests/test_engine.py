import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from qkd_engine import get_secure_key


def test_engine_execution():
    result = get_secure_key(length=512, noise=0.01, eve=False)
    assert result is not None
    assert "final_key" in result
    assert "qber" in result
    assert "secure_key_rate" in result
