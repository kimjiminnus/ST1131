import matplotlib.pyplot as plt
from scipy.stats import probplot, shapiro


def qq_plot(data):
    """Compare the sample quantiles with normal quantiles."""
    plt.figure()
    probplot(data, plot=plt)
    plt.title("QQ plot by hand")
    plt.tight_layout()
    plt.show()


def shapiro_wilk_test(data, alpha=0.05, *, verbose=True):
    """Test H0 that the population distribution is normal."""
    test = shapiro(data)
    if verbose:
        print(f"Test statistic: {test.statistic}")
        print(f"p-value: {test.pvalue}")
        print(f"alpha = {alpha}")
        if test.pvalue <= alpha:
            print("Reject H₀: The population distribution is normal.")
        else:
            print("Fail to reject H₀: The population distribution is normal.")

    return {"test_statistic": test.statistic, "p-value": test.pvalue}
