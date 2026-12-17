from math import ceil

import numpy as np
from scipy.stats import t

from .proportion import z_critical_value


def t_critical_value(n, confidence_level=0.95):
    """Return the multiplier for a two-sided confidence interval."""
    alpha = 1 - confidence_level
    quantile = 1 - alpha / 2
    return t.ppf(quantile, df=n - 1)


def mean_se(sample_std, n):
    """Return the standard error of the sample mean."""
    return sample_std / np.sqrt(n)


def mean_ci(x_bar, sample_std, n, confidence_level=0.95, verbose=True):
    """Calculate a two-sided confidence interval for the population mean."""
    multiplier = t_critical_value(n, confidence_level)
    se = mean_se(sample_std, n)
    margin_of_error = se * multiplier
    lower = x_bar - margin_of_error
    upper = x_bar + margin_of_error
    width = upper - lower

    if verbose:
        print(f"Confidence Level: {confidence_level * 100:g}%")
        print(f"Point Estimate: {x_bar}")
        print(f"Multiplier: {multiplier}")
        print(f"Standard Error: {se}")
        print(f"Margin of error: {margin_of_error}")
        print(f"Confidence Interval: {np.round((lower, upper), 3)}")
        print(f"Width: {width}")

    return {
        "multiplier": multiplier,
        "se": se,
        "margin_of_error": margin_of_error,
        "confidence_interval": [lower, upper],
        "width": width,
    }


def min_sample_size_mean(confidence_level, width, sample_std, *, round_up=False):
    """Use the full interval width. Round up for a whole number of observations."""
    multiplier = z_critical_value(confidence_level)
    n = (2 * multiplier * sample_std / width) ** 2
    if round_up:
        return ceil(n)
    return n
