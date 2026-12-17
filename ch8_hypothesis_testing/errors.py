from scipy.stats import ttest_1samp


def classify_test_error(sample, mu_0, alpha=0.05, *, null_is_true, verbose=True):
    """Print the decision given the assumed truth of H0 and return the p-value."""
    p_value = ttest_1samp(sample, popmean=mu_0).pvalue
    if verbose:
        print(f"p-value: {p_value}")
        print(f"alpha: {alpha}")

        if p_value <= alpha:
            print("p-value <= alpha, H0 is rejected")
            if null_is_true:
                print("Assuming H0 is TRUE, there is a Type 1 Error")
            else:
                print("Assuming H0 is FALSE, there is no Type 2 Error")
        else:
            print("p-value > alpha, H0 is not rejected")
            if null_is_true:
                print("Assuming H0 is TRUE, there is NO Type 1 Error")
            else:
                print("Assuming H0 is FALSE, there is a Type 2 Error")

    return p_value
