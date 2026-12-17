from scipy.stats import t


def coefficient_ci(model, confidence_level=0.95):
    """Return confidence intervals for the regression coefficients."""
    alpha = 1 - confidence_level
    intervals = model.conf_int(alpha=alpha)
    return intervals.rename(columns={0: "Lower", 1: "Upper"})


def coefficient_t_test(model, *, verbose=True, return_dic=False, simple=None):
    """Test each coefficient against zero. Use simple=False for a table by term."""
    if simple is None:
        simple = len(model.params) == 2 and model.params.index[0] == "Intercept"

    if simple:
        b0 = model.tvalues.iloc[0]
        b1 = model.tvalues.iloc[1]
        p0 = 2 * t.sf(abs(b0), df=model.df_resid)
        p1 = 2 * t.sf(abs(b1), df=model.df_resid)

        if verbose:
            print(f"beta-1 Test Statistic: {b1}")
            print(f"beta-1 p-value: {p1}")
            print("--------------------------------")
            print(f"beta-0 Test Statistic: {b0}")
            print(f"beta-0 p-value: {p0}")

        results = {
            "b0_test_statistic": b0,
            "b0_p_value": p0,
            "b1_test_statistic": b1,
            "b1_p_value": p1,
        }
    else:
        results = {}
        for term in model.params.index:
            statistic = model.tvalues[term]
            p_value = 2 * t.sf(abs(statistic), df=model.df_resid)
            if verbose:
                print(f"{term} Test Statistic: {statistic}")
                print(f"{term} p-value: {p_value}")
                print("--------------------------------")
            results[term] = {"test_statistic": statistic, "p_value": p_value}

    if return_dic:
        return results


def overall_f_test(model, *, verbose=True, return_dic=False):
    """Test the overall significance of the regression model."""
    if verbose:
        print(f"F-statistic: {model.fvalue}")
        print(f"df1: {model.df_model}")
        print(f"df2: {model.df_resid}")
        print(f"p-value of F-statistic: {model.f_pvalue}")

    if return_dic:
        return {
            "f_statistic": model.fvalue,
            "df1": model.df_model,
            "df2": model.df_resid,
            "f_pvalue": model.f_pvalue,
        }
