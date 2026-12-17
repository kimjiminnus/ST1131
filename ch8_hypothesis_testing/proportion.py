from scipy.stats import norm

from ch7_confidence_intervals import proportion_se


def proportion_test_statistic(p_hat, p_0, n, standard_error=None):
    """Calculate the z statistic using the proportion under H0."""
    if standard_error is None:
        standard_error = proportion_se(p_0, n)
    return (p_hat - p_0) / standard_error


def proportion_p_value(test_statistic, alternative="two-sided"):
    """Find the area in the tail(s) specified by the alternative hypothesis."""
    if alternative == "less":
        return norm.cdf(test_statistic)
    if alternative == "greater":
        return norm.sf(test_statistic)
    if alternative == "two-sided":
        return 2 * norm.sf(abs(test_statistic))
    raise ValueError("Use 'less', 'greater' or 'two-sided'.")


def one_proportion_z_test(p_hat, p_0, n, alternative="two-sided",
                          standard_error=None, *, verbose=True):
    """Return the standard error, z statistic and p-value for a one-proportion z-test."""
    if standard_error is None:
        standard_error = proportion_se(p_0, n)
    statistic = proportion_test_statistic(p_hat, p_0, n, standard_error)
    p_value = proportion_p_value(statistic, alternative)

    if verbose:
        sides = 2 if alternative == "two-sided" else 1
        print(f"Standard Error: {standard_error}")
        print(f"Test Statistic: {statistic}")
        print(f"{sides}-sided p-value: {p_value}")

    return {
        "standard_error": standard_error,
        "test_statistic": statistic,
        "p-value": p_value,
    }
