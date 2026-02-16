import numpy as np

class QuantumChannel:

    def __init__(self, noise_probability=0.02, eve_present=False):
        self.noise_probability = noise_probability
        self.eve_present = eve_present

    def apply_noise(self, bit):
        if np.random.rand() < self.noise_probability:
            return 1 - bit
        return bit

    def eve_intercept(self, bit, alice_basis):
        eve_basis = np.random.choice(["+", "x"])
        if eve_basis != alice_basis:
            bit = np.random.randint(0, 2)
        return bit
