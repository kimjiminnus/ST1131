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

from ch8_hypothesis_testing import (
    classify_test_error,
    mean_p_value,
    mean_test_statistic,
    one_sample_t_test,
    one_sample_t_test_from_stats,
    qq_plot,
    shapiro_wilk_test,
    one_proportion_z_test,
    proportion_p_value,
    proportion_test_statistic,
    equal_variance_test,
    independent_t_test,
    paired_t_test,
)

# Copy a template out of its triple quotes, replace each ... with your input and use one version.

# one_proportion_z_test: Standard error, z statistic and p-value for a population proportion
"""
# VERBOSE
test = one_proportion_z_test(
    p_hat=...,
    p_0=...,
    n=...,
    alternative="two-sided",
    standard_error=None,
    verbose=True
)

# NO VERBOSE
test = one_proportion_z_test(
    p_hat=...,
    p_0=...,
    n=...,
    alternative="two-sided",
    standard_error=None,
    verbose=False
)
print(
    f"standard_error = {test['standard_error']}",
    f"test_statistic = {test['test_statistic']}",
    f"p-value = {test['p-value']}"
)
"""


# one_sample_t_test: One-sample t-test using raw observations
"""
# VERBOSE
test = one_sample_t_test(
    data=...,
    mu_0=...,
    alternative="two-sided",
    confidence_level=0.95,
    axis=0,
    verbose=True
)

# NO VERBOSE
test = one_sample_t_test(
    data=...,
    mu_0=...,
    alternative="two-sided",
    confidence_level=0.95,
    axis=0,
    verbose=False
)
print(
    f"statistic = {test['statistic']}",
    f"pvalue = {test['pvalue']}",
    f"df = {test['df']}",
    f"confidence_interval = {test['confidence_interval']}"
)
"""


# one_sample_t_test_from_stats: One-sample t-test using summary statistics
"""
# VERBOSE
test = one_sample_t_test_from_stats(
    x_bar=...,
    mu_0=...,
    n=...,
    sample_std=...,
    alternative="two-sided",
    confidence_level=0.95,
    standard_error=None,
    verbose=True,
    interval_decimals=7
)

# NO VERBOSE
test = one_sample_t_test_from_stats(
    x_bar=...,
    mu_0=...,
    n=...,
    sample_std=...,
    alternative="two-sided",
    confidence_level=0.95,
    standard_error=None,
    verbose=False,
    interval_decimals=7
)
print(
    f"standard_error = {test['standard_error']}",
    f"test_statistic = {test['test_statistic']}",
    f"p-value = {test['p-value']}",
    f"confidence_interval = {test['confidence_interval']}"
)
"""


# equal_variance_test: Levene’s test for equal variances
"""
variance_p = equal_variance_test(
    sample_1=...,
    sample_2=...
)
print(f"variance_p = {variance_p}")
"""


# independent_t_test: Two independent samples with equal or unequal variances
"""
# VERBOSE
test = independent_t_test(
    sample_1=...,
    sample_2=...,
    alternative="two-sided",
    confidence_level=0.95,
    levene_alpha=0.05,
    verbose=True
)

# NO VERBOSE
test = independent_t_test(
    sample_1=...,
    sample_2=...,
    alternative="two-sided",
    confidence_level=0.95,
    levene_alpha=0.05,
    verbose=False
)
print(
    f"test_statistic = {test['test_statistic']}",
    f"df = {test['df']}",
    f"p-value = {test['p-value']}",
    f"confidence_interval = {test['confidence_interval']}"
)
"""


# paired_t_test: Paired t-test for the mean difference between matched observations
"""
# VERBOSE
test = paired_t_test(
    sample_1=...,
    sample_2=...,
    alternative="two-sided",
    confidence_level=0.95,
    verbose=True
)

# NO VERBOSE
test = paired_t_test(
    sample_1=...,
    sample_2=...,
    alternative="two-sided",
    confidence_level=0.95,
    verbose=False
)
print(
    f"test_statistic = {test['test_statistic']}",
    f"df = {test['df']}",
    f"p-value = {test['p-value']}",
    f"confidence_interval = {test['confidence_interval']}"
)
"""


# qq_plot: Normal QQ plot
"""
qq_plot(
    data=...
)
"""


# shapiro_wilk_test: Shapiro–Wilk test for normality
"""
# VERBOSE
test = shapiro_wilk_test(
    data=...,
    alpha=0.05,
    verbose=True
)

# NO VERBOSE
test = shapiro_wilk_test(
    data=...,
    alpha=0.05,
    verbose=False
)
print(
    f"test_statistic = {test['test_statistic']}",
    f"p-value = {test['p-value']}"
)
"""


# proportion_test_statistic: z statistic for a population proportion
"""
z = proportion_test_statistic(
    p_hat=...,
    p_0=...,
    n=...,
    standard_error=None
)
print(f"z = {z}")
"""


# proportion_p_value: p-value for a z statistic
"""
p_value = proportion_p_value(
    test_statistic=...,
    alternative="two-sided"
)
print(f"p_value = {p_value}")
"""


# mean_test_statistic: t statistic for a population mean
"""
t = mean_test_statistic(
    x_bar=...,
    mu_0=...,
    n=...,
    sample_std=...,
    standard_error=None
)
print(f"t = {t}")
"""


# mean_p_value: p-value for a t statistic
"""
p_value = mean_p_value(
    test_statistic=...,
    n=...,
    alternative="two-sided"
)
print(f"p_value = {p_value}")
"""


# classify_test_error: Type I or Type II error given the truth of the null hypothesis
"""
# VERBOSE
p_value = classify_test_error(
    sample=...,
    mu_0=...,
    alpha=0.05,
    null_is_true=...,
    verbose=True
)

# NO VERBOSE
p_value = classify_test_error(
    sample=...,
    mu_0=...,
    alpha=0.05,
    null_is_true=...,
    verbose=False
)
print(f"p_value = {p_value}")
"""
