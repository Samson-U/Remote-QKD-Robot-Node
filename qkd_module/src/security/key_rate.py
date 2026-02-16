def calculate_secure_key_rate(sifted_length, qber):
    if qber >= 0.5:
        return 0

    return sifted_length * (1 - 2 * qber)
