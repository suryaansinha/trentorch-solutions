import numpy as np

def solve(y_true, y_pred):
    """Compute mean squared error between aligned numeric targets and predictions."""
    n = len(y_true)

    squared_errors = [
        (actual - predicted) ** 2
        for actual, predicted in zip(y_true, y_pred)
        ]

    return float(sum(squared_errors) / n)
