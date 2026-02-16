import numpy as np
import time

def generate_bits(length):
    np.random.seed(int(time.time_ns() % (2**32 - 1)))
    return np.random.randint(0, 2, length).tolist()
