import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import sklearn
import scipy
import statsmodels as sm

# Find the chapter packages when running this file directly.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from ch9_linear_regression import (
    cooks_distance,
    plot_residual_diagnostics,
    coefficient_ci,
    coefficient_t_test,
    overall_f_test,
    predict_mean,
    fit_ols,
)

# Copy a template out of its triple quotes, replace each ... with your input and use one version.

# fit_ols: Fit a least squares regression. Use a list of names even for one predictor
"""
# VERBOSE
model, coefficients, residuals, statistics = fit_ols(
    predictors=[...],
    response=...,
    data=...,
    verbose=True,
    return_summary=True
)

# NO VERBOSE
model, coefficients, residuals, statistics = fit_ols(
    predictors=[...],
    response=...,
    data=...,
    verbose=False,
    return_summary=True
)
print(f"model = {model.model.formula}")
for term, coefficient in coefficients.items():
    print(term)
    print(
        f"estimate = {coefficient['estimate']}",
        f"standard_error = {coefficient['standard_error']}",
        f"t_value = {coefficient['t_value']}",
        f"p_value = {coefficient['p_value']}"
    )
print(
    f"residual_standard_error = {residuals['residual_standard_error']}",
    f"residual_df = {residuals['residual_df']}"
)
print(
    f"r_squared = {statistics['r_squared']}",
    f"adjusted_r_squared = {statistics['adjusted_r_squared']}",
    f"f_value = {statistics['f_value']}",
    f"f_pvalue = {statistics['f_pvalue']}"
)
"""


# coefficient_ci: Confidence intervals for regression coefficients
"""
intervals = coefficient_ci(
    model=...,
    confidence_level=0.95
)
print(intervals.to_string())
"""


# predict_mean: Estimated mean response and confidence interval. Supply a dictionary of column names and lists
"""
predictions = predict_mean(
    model=...,
    new_data=...,
    confidence_level=0.95
)
print(predictions.to_string())
"""


# overall_f_test: F-test for overall model significance
"""
# VERBOSE
test = overall_f_test(
    model=...,
    verbose=True,
    return_dic=True
)

# NO VERBOSE
test = overall_f_test(
    model=...,
    verbose=False,
    return_dic=True
)
print(
    f"f_statistic = {test['f_statistic']}",
    f"df1 = {test['df1']}",
    f"df2 = {test['df2']}",
    f"f_pvalue = {test['f_pvalue']}"
)
"""


# coefficient_t_test: t-test for each regression coefficient
"""
# VERBOSE
tests = coefficient_t_test(
    model=...,
    verbose=True,
    return_dic=True,
    simple=False
)

# NO VERBOSE
tests = coefficient_t_test(
    model=...,
    verbose=False,
    return_dic=True,
    simple=False
)
for term, test in tests.items():
    print(term)
    print(
        f"test_statistic = {test['test_statistic']}",
        f"p_value = {test['p_value']}"
    )
"""


# plot_residual_diagnostics: Check regression assumptions using residual plots
"""
plot_residual_diagnostics(
    model=...,
    data=None
)
"""


# cooks_distance: Standardised residuals and Cook’s distances for all observations
"""
# VERBOSE
diagnostics = cooks_distance(
    model=...,
    data=...,
    return_data=True,
    plot=False,
    verbose=True
)

# NO VERBOSE
diagnostics = cooks_distance(
    model=...,
    data=...,
    return_data=True,
    plot=False,
    verbose=False
)
print(diagnostics.to_string())
"""
