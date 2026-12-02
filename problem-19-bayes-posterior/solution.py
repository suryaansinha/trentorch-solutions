import numpy as np


def solve(prior, likelihood_h1, likelihood_h0):

    if not all(0 <= x <= 1 for x in
               (prior, likelihood_h1, likelihood_h0)):
        raise ValueError("Probabilities must be between 0 and 1")

    numerator = prior * likelihood_h1

    denominator = (
        prior * likelihood_h1
        + (1 - prior) * likelihood_h0
    )

    if denominator == 0:
        raise ValueError("Posterior is undefined")

    return numerator / denominator
