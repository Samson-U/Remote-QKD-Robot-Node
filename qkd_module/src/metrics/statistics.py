import math

def shannon_entropy(bits):
    if len(bits) == 0:
        return 0.0

    count_0 = bits.count(0)
    count_1 = bits.count(1)

    p0 = count_0 / len(bits)
    p1 = count_1 / len(bits)

    entropy = 0.0

    if p0 > 0:
        entropy -= p0 * math.log2(p0)

    if p1 > 0:
        entropy -= p1 * math.log2(p1)

    return entropy


def key_efficiency(final_length, initial_length):
    if initial_length == 0:
        return 0.0

    return final_length / initial_length
