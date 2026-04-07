import numpy as np

def error(freq_est,freq_real):
    return np.mean((freq_est - freq_real) ** 2)