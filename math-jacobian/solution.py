import numpy as np


def jacobian(f, x: np.ndarray, eps: float = 1e-5) -> np.ndarray:
    x = np.asarray(x, dtype=float)
    n = x.size
    m = np.atleast_1d(f(x)).size
    J = np.zeros((m, n))
    for j in range(n):
        step = np.zeros(n)
        step[j] = eps
        f_plus = np.atleast_1d(f(x + step)).astype(float)
        f_minus = np.atleast_1d(f(x - step)).astype(float)
        J[:, j] = (f_plus - f_minus) / (2 * eps)
    return J
