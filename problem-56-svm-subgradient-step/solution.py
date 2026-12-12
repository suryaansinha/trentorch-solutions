import numpy as np


def solve(X, y, w, lr, reg):
    X = np.asarray(X, dtype=float)
    y = np.asarray(y, dtype=float)
    w = np.asarray(w, dtype=float)

    margins = y * (X @ w)
    viol = margins < 1.0                      # strict: margin >= 1 contributes nothing
    g = w - reg * (y[viol, None] * X[viol]).sum(axis=0)
    return w - lr * g
