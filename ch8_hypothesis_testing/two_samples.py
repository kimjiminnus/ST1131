import numpy as np
from scipy.stats import levene, ttest_1samp, ttest_ind, ttest_rel


def equal_variance_test(sample_1, sample_2):
    """Return the p-value from Levene's test."""
    return levene(sample_1, sample_2).pvalue


def independent_t_test(sample_1, sample_2, alternative="two-sided",
                       confidence_level=0.95, levene_alpha=0.05, *, verbose=True):
    """Compare the population means of two independent groups."""
    variance_p = equal_variance_test(sample_1, sample_2)
    equal_var = variance_p > levene_alpha
    test = ttest_ind(sample_1, sample_2, equal_var=equal_var, alternative=alternative)
    ci = test.confidence_interval(confidence_level)

    if verbose:
        print(f"Levene's test p-value: {variance_p}")
        if equal_var:
            print("Fail to reject H₀: σ₁² = σ₂² (equal population variances)")
        else:
            print("Reject H₀: σ₁² = σ₂² (equal population variances)")
        print(f"Test statistic: {round(test.statistic, 4)}")
        print(f"df: {test.df}")
        print(f"p-value: {test.pvalue}")
        print(f"{confidence_level * 100:g}% CI for mu_X - mu_Y: "
              f"({round(ci.low, 2)}, {round(ci.high, 2)})")

    return {
        "test_statistic": test.statistic,
        "df": test.df,
        "p-value": test.pvalue,
        "confidence_interval": [ci.low, ci.high],
    }


def paired_t_test(sample_1, sample_2, alternative="two-sided",
                  confidence_level=0.95, *, verbose=True):
    """Test the mean paired difference, sample_1 minus sample_2."""
    test = ttest_rel(sample_1, sample_2, alternative=alternative)
    interval = test.confidence_interval(confidence_level)
    ci = [interval.low, interval.high]

    if verbose:
        print(f"Test Statistic: {test.statistic}")
        print(f"p-value: {test.pvalue}")
        print(f"df: {test.df}")
        print(f"{confidence_level * 100:g}% Confidence Interval: {ci}")

        # Check against a one-sample t-test on the paired differences.
        differences = np.asarray(sample_1) - np.asarray(sample_2)
        check = ttest_1samp(differences, popmean=0, alternative=alternative)
        if test == check:
            print("Dependent test yields EQUAL results as a 1-sample t-test.")
        else:
            print("Dependent test yields UNEQUAL results as a 1-sample t-test.")

    return {
        "test_statistic": test.statistic,
        "df": test.df,
        "p-value": test.pvalue,
        "confidence_interval": ci,
    }
