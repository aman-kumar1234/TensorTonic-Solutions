import numpy as np

def covariance_matrix(X: list) -> np.ndarray:
    A = np.array(X)
    cov = np.cov(A, rowvar=False)
    return np.atleast_2d(cov)