import numpy as np

def sample_var_std(x: list) -> dict:
    A = np.array(x)
    mean = np.mean(A)
    n = len(A)

    variance = 0
    for i in A:
        variance += (i - mean) ** 2

    variance = variance / (n - 1)
    std = variance ** 0.5

    return {
        "variance": variance,
        "standard_deviation": std
    }