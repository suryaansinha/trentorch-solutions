import numpy as np


def solve(y, scores):
    """Implement Linear SVM Hinge Loss from the mathematical contract in README.md."""
    y = np.asarray(y, dtype=float)
    s = np.asarray(scores, dtype=float)
    return float(np.mean(np.maximum(0.0, 1.0 - y * s)))
