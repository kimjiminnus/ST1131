from math import ceil, isclose

from scipy.stats import norm

from ch7_confidence_intervals import mean_se


def sampling_dist_mean(mu, sigma, n, verbose=True):
    """Mean, variance and standard deviation of the sample mean."""
    if n <= 0 or sigma < 0:
        raise ValueError("Use a positive sample size and a non-negative standard deviation.")
    variance = sigma ** 2 / n
    sd = mean_se(sigma, n)

    if verbose:
        print(f"Mean of X-bar: {mu}")
        print(f"Variance of X-bar: {variance}")
        print(f"Standard deviation of X-bar: {sd}")

    return {
        "mean": mu,
        "variance": variance,
        "sd": sd,
    }


def mean_probability(mu, sigma, n, lower=None, upper=None):
    """Find a probability for X-bar when its sampling distribution is normal or approximately normal."""
    if lower is None and upper is None:
        raise ValueError("Provide a lower limit, an upper limit or both.")

    if n <= 0 or sigma < 0:
        raise ValueError("Use a positive sample size and a non-negative standard deviation.")
    if lower is not None and upper is not None and lower > upper:
        raise ValueError("The lower limit cannot exceed the upper limit.")

    # With no variation, every sample mean equals mu.
    if sigma == 0:
        return float((lower is None or lower <= mu) and (upper is None or mu <= upper))

    sd = mean_se(sigma, n)
    distribution = norm(loc=mu, scale=sd)

    if lower is None:
        return distribution.cdf(upper)
    if upper is None:
        return distribution.sf(lower)
    # In the right tail both cumulative probabilities can round to 1.
    if lower > mu:
        return distribution.sf(lower) - distribution.sf(upper)
    return distribution.cdf(upper) - distribution.cdf(lower)


def min_sample_size_se(sigma, max_se, round_up=True):
    """Find the smallest n for which sigma / sqrt(n) is at most max_se."""
    if sigma < 0 or max_se <= 0:
        raise ValueError("Use a non-negative sigma and a positive maximum SE.")

    n = (sigma / max_se) ** 2
    if not round_up:
        return n

    # Avoid rounding 49.000000000000014 up to 50.
    if isclose(n, round(n), rel_tol=1e-15):
        n = round(n)
    return max(1, ceil(n))
