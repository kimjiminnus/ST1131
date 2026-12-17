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

from ch7_confidence_intervals import (
    mean_ci,
    mean_se,
    min_sample_size_mean,
    t_critical_value,
    min_sample_size_proportion,
    proportion_ci,
    proportion_se,
    z_critical_value,
)

# Copy a template out of its triple quotes, replace each ... with your input and use one version.

# mean_ci: Confidence interval for the population mean
"""
# VERBOSE
interval = mean_ci(
    x_bar=...,
    sample_std=...,
    n=...,
    confidence_level=0.95,
    verbose=True
)

# NO VERBOSE
interval = mean_ci(
    x_bar=...,
    sample_std=...,
    n=...,
    confidence_level=0.95,
    verbose=False
)
print(
    f"multiplier = {interval['multiplier']}",
    f"se = {interval['se']}",
    f"margin_of_error = {interval['margin_of_error']}",
    f"confidence_interval = {interval['confidence_interval']}",
    f"width = {interval['width']}"
)
"""


# proportion_ci: Confidence interval for the population proportion
"""
# VERBOSE
interval = proportion_ci(
    p_hat=...,
    n=...,
    confidence_level=0.95,
    verbose=True
)

# NO VERBOSE
interval = proportion_ci(
    p_hat=...,
    n=...,
    confidence_level=0.95,
    verbose=False
)
print(
    f"phat = {interval['phat']}",
    f"se = {interval['se']}",
    f"multiplier = {interval['multiplier']}",
    f"margin_of_error = {interval['margin_of_error']}",
    f"confidence_interval = {interval['confidence_interval']}",
    f"width = {interval['width']}"
)
"""


# mean_se: Standard error of the sample mean
"""
se = mean_se(
    sample_std=...,
    n=...
)
print(f"se = {se}")
"""


# proportion_se: Standard error of the sample proportion
"""
se = proportion_se(
    p_hat=...,
    n=...
)
print(f"se = {se}")
"""


# t_critical_value: t multiplier with n − 1 degrees of freedom
"""
multiplier = t_critical_value(
    n=...,
    confidence_level=0.95
)
print(f"multiplier = {multiplier}")
"""


# z_critical_value: Standard normal multiplier
"""
multiplier = z_critical_value(
    confidence_level=0.95
)
print(f"multiplier = {multiplier}")
"""


# min_sample_size_mean: Minimum sample size for a mean given the full interval width
"""
sample_size = min_sample_size_mean(
    confidence_level=...,
    width=...,
    sample_std=...,
    round_up=False
)
print(f"sample_size = {sample_size}")
"""


# min_sample_size_proportion: Minimum sample size for a proportion given the full interval width
"""
sample_size = min_sample_size_proportion(
    multiplier=...,
    width=...,
    p=0.5,
    round_up=False
)
print(f"sample_size = {sample_size}")
"""
