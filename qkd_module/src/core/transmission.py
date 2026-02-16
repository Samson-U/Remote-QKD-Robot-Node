import numpy as np

def simulate_transmission(alice_bits, alice_basis, bob_basis, channel):
    bob_results = []

    for i in range(len(alice_bits)):
        bit = alice_bits[i]

        if channel.eve_present:
            bit = channel.eve_intercept(bit, alice_basis[i])

        bit = channel.apply_noise(bit)

        if alice_basis[i] == bob_basis[i]:
            measured_bit = bit
        else:
            measured_bit = np.random.randint(0, 2)

        bob_results.append(measured_bit)

    return bob_results
