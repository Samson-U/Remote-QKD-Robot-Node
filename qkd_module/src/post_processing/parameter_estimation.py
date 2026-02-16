import random

def parameter_estimation(alice_key, bob_key, estimation_ratio=0.2):
    length = len(alice_key)

    if length == 0:
        return [], [], 1.0

    sample_size = int(length * estimation_ratio)
    sample_indices = random.sample(range(length), sample_size)

    errors = 0

    for i in sample_indices:
        if alice_key[i] != bob_key[i]:
            errors += 1

    qber = errors / sample_size if sample_size > 0 else 1.0

    remaining_alice = []
    remaining_bob = []

    for i in range(length):
        if i not in sample_indices:
            remaining_alice.append(alice_key[i])
            remaining_bob.append(bob_key[i])

    return remaining_alice, remaining_bob, qber
