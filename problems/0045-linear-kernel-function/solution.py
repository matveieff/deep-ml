import numpy as np

def kernel_function(x1, x2):
    x = x1 * x2
    return np.sum(x)
