import numpy as np
from statsmodels.formula.api import ols


def fit_ols(predictors, response, data, verbose=True, return_summary=False):
    """Use a column name for Simple LR, a list for MLR or [] for an intercept only."""
    if isinstance(predictors, str):
        terms = predictors
    elif len(predictors) == 0:
        terms = "1"
    else:
        terms = " + ".join(predictors)

    formula = response + " ~ " + terms
    model = ols(formula, data=data).fit()

    # Use the SLR layout only for one named slope and an intercept.
    simple = isinstance(predictors, str) and list(model.params.index) == ["Intercept", terms]

    residual_se = np.sqrt(model.mse_resid)
    if verbose:
        if simple:
            _print_simple(model, residual_se)
        else:
            _print_multiple(model, residual_se)

    if not return_summary:
        return model

    coefficients = {}
    for term in model.params.index:
        coefficients[term] = {
            "estimate": model.params[term],
            "standard_error": model.bse[term],
            "t_value": model.tvalues[term],
            "p_value": model.pvalues[term],
        }

    residuals = {
        "residual_standard_error": residual_se,
        "residual_df": model.df_resid,
    }
    statistics = {
        "r_squared": model.rsquared,
        "adjusted_r_squared": model.rsquared_adj,
        "f_value": model.fvalue,
        "f_pvalue": model.f_pvalue,
    }

    if simple:
        return model, coefficients["Intercept"], coefficients[terms], residuals, statistics

    statistics["f_value"] = float(model.fvalue)
    statistics["f_pvalue"] = float(model.f_pvalue)
    return model, coefficients, residuals, statistics


def _print_simple(model, residual_se):
    """Display the fitted equation and the two coefficients."""
    b0 = model.params.iloc[0]
    b1 = model.params.iloc[1]
    print(f"Fitted Equation: Y = {round(b0, 6)} + {round(b1, 6)} X")

    for i in range(2):
        print(f"b_{i} estimate: {model.params.iloc[i]}")
        print(f"b_{i} standard error: {model.bse.iloc[i]}")
        print(f"b_{i} t-value: {model.tvalues.iloc[i]}")
        print(f"b_{i} p-value: {model.pvalues.iloc[i]}")
        print("\n")

    print(f"residual standard error: {residual_se}")
    print(f"residual df: {model.df_resid}")
    print("\n")
    print(f"Model R-squared: {model.rsquared}")
    print(f"Model adjusted R-squared: {model.rsquared_adj}")
    print(f"Model F-value: {model.fvalue}")
    print(f"Model F p-value: {model.f_pvalue}")


def _print_multiple(model, residual_se):
    """Display each term in the fitted model."""
    print("Fitted Equation:")
    for term, estimate in model.params.items():
        print(f"{term}: {estimate}")

    for term in model.params.index:
        print(f"\n{term} estimate: {model.params[term]}")
        print(f"{term} standard error: {model.bse[term]}")
        print(f"{term} t-value: {model.tvalues[term]}")
        print(f"{term} p-value: {model.pvalues[term]}")

    print(f"\nResidual standard error: {residual_se}")
    print(f"Residual df: {model.df_resid}")
    print(f"\nModel R-squared: {model.rsquared}")
    print(f"Model adjusted R-squared: {model.rsquared_adj}")
    print(f"Model F-value: {model.fvalue}")
    print(f"Model F p-value: {model.f_pvalue}")
