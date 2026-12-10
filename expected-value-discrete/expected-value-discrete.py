
import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    A = np.array(x)
    B = np.array(p)

    weighted_sum = 0

    for i in range(len(A)):
        weighted_sum += A[i] * B[i]

    return float(weighted_sum)
