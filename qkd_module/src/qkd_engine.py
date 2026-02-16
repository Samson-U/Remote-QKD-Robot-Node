from .core.bit_generator import generate_bits
from .core.basis_selector import choose_basis
from .core.channel import QuantumChannel
from .core.transmission import simulate_transmission

from .post_processing.sifting import sift_key
from .post_processing.parameter_estimation import parameter_estimation
from .post_processing.error_correction import error_correction
from .post_processing.privacy_amplification import privacy_amplification

from .security.eavesdrop_detector import detect_eavesdrop
from .security.key_rate import calculate_secure_key_rate


class QKDEngine:

    def __init__(
        self,
        key_length=1024,
        noise_probability=0.02,
        eve_present=False,
        estimation_ratio=0.2
    ):
        self.key_length = key_length
        self.noise_probability = noise_probability
        self.eve_present = eve_present
        self.estimation_ratio = estimation_ratio

    def run(self):
        alice_bits = generate_bits(self.key_length)
        alice_basis = choose_basis(self.key_length)
        bob_basis = choose_basis(self.key_length)

        channel = QuantumChannel(
            noise_probability=self.noise_probability,
            eve_present=self.eve_present
        )

        bob_results = simulate_transmission(
            alice_bits,
            alice_basis,
            bob_basis,
            channel
        )

        sifted_alice, sifted_bob = sift_key(
            alice_bits,
            bob_results,
            alice_basis,
            bob_basis
        )

        remaining_alice, remaining_bob, qber = parameter_estimation(
            sifted_alice,
            sifted_bob,
            self.estimation_ratio
        )

        if detect_eavesdrop(qber):
            return None

        corrected_key = error_correction(
            remaining_alice,
            remaining_bob
        )

        final_key = privacy_amplification(corrected_key)

        secure_rate = calculate_secure_key_rate(
            len(sifted_alice),
            qber
        )

        return {
            "final_key": final_key,
            "qber": qber,
            "secure_key_rate": secure_rate,
            "final_length": len(final_key)
        }


def get_secure_key(length=1024, noise=0.02, eve=False):
    engine = QKDEngine(
        key_length=length,
        noise_probability=noise,
        eve_present=eve
    )
    return engine.run()
