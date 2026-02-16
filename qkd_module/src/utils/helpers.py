import numpy as np

def set_seed(seed_value):
    np.random.seed(seed_value)

def bits_to_string(bits):
    return "".join(map(str, bits))


def string_to_bits(bit_string):
    return [int(b) for b in bit_string]
