import numpy as np


def solve(X, y, w):
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    w = np.asarray(w, dtype=float)

    z = X @ w
    p = 0.5 * (1.0 + np.tanh(0.5 * z))  # stable sigmoid
    r = p - y
    n = X.shape[0]

    grad_w = X.T @ r / n
    grad_b = float(np.mean(r))
    return grad_w, grad_b
