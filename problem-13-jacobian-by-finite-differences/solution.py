import numpy as np


def solve(f, x, h=1e-05):
    """Implement Jacobian by Finite Differences from the mathematical contract in README.md."""
    x = np.asarray(x, dtype=float)
    n = x.size
    m = np.asarray(f(x), dtype=float).size
    J = np.zeros((m, n))
    for i in range(n):
        step = np.zeros(n)
        step[i] = h
        f_plus = np.asarray(f(x+step), dtype=float)
        f_minu = np.asarray(f(x-step), dtype=float)
        J[:, i] = (f_plus - f_minu) / (2*h)
    return J
