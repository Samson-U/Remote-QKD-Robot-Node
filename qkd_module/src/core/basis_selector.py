import numpy as np
import time

def choose_basis(length):
    np.random.seed(int(time.time_ns() % (2**32 - 1)))
    return np.random.choice(["+", "x"], length).tolist()
