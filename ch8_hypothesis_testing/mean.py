import numpy as np
from scipy.stats import t, ttest_1samp

from ch7_confidence_intervals import mean_ci, mean_se


def mean_test_statistic(x_bar, mu_0, n, sample_std, standard_error=None):
    """Calculate the t statistic under H0: mu = mu_0."""
    if standard_error is None:
        standard_error = mean_se(sample_std, n)
    return (x_bar - mu_0) / standard_error


def mean_p_value(test_statistic, n, alternative="two-sided"):
    """Find the area in the tail(s) specified by the alternative hypothesis."""
    df = n - 1
    if alternative == "less":
        return t.cdf(test_statistic, df)
    if alternative == "greater":
        return t.sf(test_statistic, df)
    if alternative == "two-sided":
        return 2 * t.sf(abs(test_statistic), df)
    raise ValueError("Use 'less', 'greater' or 'two-sided'.")


def one_sample_t_test_from_stats(x_bar, mu_0, n, sample_std, alternative="two-sided",
                                 confidence_level=0.95, standard_error=None, *,
                                 verbose=True, interval_decimals=7):
    """Use summary statistics. A supplied SE applies to the test only."""
    if standard_error is None:
        standard_error = mean_se(sample_std, n)
    statistic = mean_test_statistic(x_bar, mu_0, n, sample_std, standard_error)
    p_value = mean_p_value(statistic, n, alternative)

    # The original helper always reports a two-sided confidence interval.
    interval = mean_ci(x_bar, sample_std, n, confidence_level, verbose=False)
    ci = interval["confidence_interval"]
    if interval_decimals is not None:
        ci = np.round(ci, interval_decimals)

    if verbose:
        sides = 2 if alternative == "two-sided" else 1
        print(f"Standard Error: {standard_error}")
        print(f"Test Statistic: {statistic}")
        print(f"{sides}-sided p-value: {p_value}")
        print(f"{confidence_level * 100:g}% Confidence Interval: {ci}")

    return {
        "standard_error": standard_error,
        "test_statistic": statistic,
        "p-value": p_value,
        "confidence_interval": ci,
    }


def one_sample_t_test(data, mu_0, alternative="two-sided", confidence_level=0.95,
                      axis=0, *, verbose=True):
    """Use raw observations for a one-sample t-test."""
    test = ttest_1samp(data, popmean=mu_0, alternative=alternative, axis=axis)
    interval = test.confidence_interval(confidence_level)
    ci = [interval.low, interval.high]

    if verbose:
        print(f"Test statistic: {test.statistic}")
        print(f"p-value: {test.pvalue}")
        print(f"df: {test.df}")
        print(f"Confidence Interval: {ci}")

    return {
        "statistic": test.statistic,
        "pvalue": test.pvalue,
        "df": test.df,
        "confidence_interval": ci,
    }
