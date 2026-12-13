import numpy as np


def solve(grad, direction):
    g = np.asarray(grad, dtype=float)
    d = np.asarray(direction, dtype=float)
    norm = np.linalg.norm(d)
    if norm == 0.0:
        return float("nan")
    return float(g @ d / norm)
