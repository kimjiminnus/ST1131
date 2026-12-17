from math import isclose

from scipy.stats import norm

from ch7_confidence_intervals import proportion_se


def sampling_dist_proportion(p, n, verbose=True):
    """Mean, variance and standard deviation of the sample proportion."""
    if n <= 0 or not 0 <= p <= 1:
        raise ValueError("Use a positive sample size and a probability between 0 and 1.")
    variance = p * (1 - p) / n
    sd = proportion_se(p, n)

    if verbose:
        print(f"Mean of p-hat: {p}")
        print(f"Variance of p-hat: {variance}")
        print(f"Standard deviation of p-hat: {sd}")

    return {
        "mean": p,
        "variance": variance,
        "sd": sd,
    }


def normal_approximation(p, n, verbose=True):
    """Check the Topic 6 condition for the sample proportion."""
    if n <= 0 or not 0 <= p <= 1:
        raise ValueError("Use a positive sample size and a probability between 0 and 1.")
    value = n * p * (1 - p)
    if isclose(value, 5, rel_tol=1e-15):
        value = 5.0
    if verbose:
        print(f"np(1-p): {value}")
        print(f"Normal approximation appropriate: {value >= 5}")
    return bool(value >= 5)


def proportion_probability(p, n, lower=None, upper=None):
    """Approximate a probability for p-hat using the normal curve."""
    if not normal_approximation(p, n, verbose=False):
        raise ValueError("The normal approximation requires np(1-p) >= 5.")
    if lower is None and upper is None:
        raise ValueError("Provide a lower limit, an upper limit or both.")

    sd = proportion_se(p, n)
    distribution = norm(loc=p, scale=sd)

    if lower is None:
        return distribution.cdf(upper)
    if upper is None:
        return distribution.sf(lower)
    if lower > upper:
        raise ValueError("The lower limit cannot exceed the upper limit.")
    # In the right tail both cumulative probabilities can round to 1.
    if lower > p:
        return distribution.sf(lower) - distribution.sf(upper)
    return distribution.cdf(upper) - distribution.cdf(lower)
