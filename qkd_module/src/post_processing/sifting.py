def sift_key(alice_bits, bob_bits, alice_basis, bob_basis):
    sifted_alice = []
    sifted_bob = []

    for i in range(len(alice_bits)):
        if alice_basis[i] == bob_basis[i]:
            sifted_alice.append(alice_bits[i])
            sifted_bob.append(bob_bits[i])

    return sifted_alice, sifted_bob
