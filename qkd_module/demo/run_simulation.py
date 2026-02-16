import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from src.qkd_engine import get_secure_key


def run_simulation(length, noise, eve):
    result = get_secure_key(length=length, noise=noise, eve=eve)

    print("QKD Advanced Simulation")
    print("-" * 50)
    print("Key Length Requested:", length)
    print("Channel Noise Probability:", noise)
    print("Eavesdropper Present:", eve)
    print("-" * 50)

    if result is None:
        print("Eavesdropping Detected")
        print("Key Generation Aborted")
        print("-" * 50)
        return

    print("QBER:", result["qber"])
    print("Secure Key Rate:", result["secure_key_rate"])
    print("Final Key Length:", result["final_length"])
    print("Final Key:")
    print(result["final_key"])
    print("-" * 50)


if __name__ == "__main__":
    run_simulation(length=2048, noise=0.02, eve=False)
    run_simulation(length=2048, noise=0.02, eve=True)
