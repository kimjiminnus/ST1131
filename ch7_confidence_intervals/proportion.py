from math import ceil

import numpy as np
from scipy.stats import norm


def z_critical_value(confidence_level=0.95):
    """Return the multiplier for a two-sided confidence interval."""
    alpha = 1 - confidence_level
    quantile = 1 - alpha / 2
    return norm.ppf(quantile)


def proportion_se(p_hat, n):
    """Return the standard error of the sample proportion."""
    return np.sqrt(p_hat * (1 - p_hat) / n)


def proportion_ci(p_hat, n, confidence_level=0.95, verbose=True):
    """Calculate a two-sided confidence interval for the population proportion."""
    multiplier = z_critical_value(confidence_level)
    se = proportion_se(p_hat, n)
    margin_of_error = se * multiplier
    lower = p_hat - margin_of_error
    upper = p_hat + margin_of_error
    width = upper - lower

    if verbose:
        print(f"Confidence Level: {confidence_level * 100:g}%")
        print(f"Point Estimate: {p_hat}")
        print(f"Standard Error: {se}")
        print(f"Multiplier: {multiplier}")
        print(f"Margin of error: {margin_of_error}")
        print(f"Confidence Interval: {np.round((lower, upper), 3)}")
        print(f"Width: {width}")

    return {
        "phat": p_hat,
        "se": se,
        "multiplier": multiplier,
        "margin_of_error": margin_of_error,
        "confidence_interval": [lower, upper],
        "width": width,
    }


def min_sample_size_proportion(multiplier, width, p=0.5, *, round_up=False):
    """Use the full interval width. Round up for a whole number of observations."""
    n = (2 * multiplier / width) ** 2 * p * (1 - p)
    if round_up:
        return ceil(n)
    return n
