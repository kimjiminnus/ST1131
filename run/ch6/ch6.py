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

from ch6_sampling_distributions import (
    mean_probability,
    min_sample_size_se,
    sampling_dist_mean,
    normal_approximation,
    proportion_probability,
    sampling_dist_proportion,
    plot_sampling_distribution,
    simulate_sample_means,
    simulate_sample_proportions,
)

# Copy a template out of its triple quotes, replace each ... with your input and use one version.

# sampling_dist_mean: Mean, variance and standard deviation of the sample mean
"""
# VERBOSE
sampling = sampling_dist_mean(
    mu=...,
    sigma=...,
    n=...,
    verbose=True
)

# NO VERBOSE
sampling = sampling_dist_mean(
    mu=...,
    sigma=...,
    n=...,
    verbose=False
)
print(
    f"mean = {sampling['mean']}",
    f"variance = {sampling['variance']}",
    f"sd = {sampling['sd']}"
)
"""


# sampling_dist_proportion: Mean, variance and standard deviation of the sample proportion
"""
# VERBOSE
sampling = sampling_dist_proportion(
    p=...,
    n=...,
    verbose=True
)

# NO VERBOSE
sampling = sampling_dist_proportion(
    p=...,
    n=...,
    verbose=False
)
print(
    f"mean = {sampling['mean']}",
    f"variance = {sampling['variance']}",
    f"sd = {sampling['sd']}"
)
"""


# normal_approximation: Check whether n p(1 − p) ≥ 5
"""
# VERBOSE
valid = normal_approximation(
    p=...,
    n=...,
    verbose=True
)

# NO VERBOSE
valid = normal_approximation(
    p=...,
    n=...,
    verbose=False
)
print(f"valid = {valid}")
"""


# mean_probability: Probability for the sample mean. Fill in either limit or both
"""
probability = mean_probability(
    mu=...,
    sigma=...,
    n=...,
    lower=None,
    upper=...
)
print(f"probability = {probability}")
"""


# proportion_probability: Normal approximation for the sample proportion. Fill in either limit or both
"""
probability = proportion_probability(
    p=...,
    n=...,
    lower=None,
    upper=...
)
print(f"probability = {probability}")
"""


# min_sample_size_se: Minimum sample size for a given maximum standard error
"""
sample_size = min_sample_size_se(
    sigma=...,
    max_se=...,
    round_up=True
)
print(f"sample_size = {sample_size}")
"""


# simulate_sample_means: Simulate N sample means. For a normal population supply mu and sigma
"""
sample_means = simulate_sample_means(
    n=...,
    N=...,
    distribution="normal",
    mu=...,
    sigma=...,
    population=None
)
print(f"sample_means = {sample_means}")
"""


# simulate_sample_proportions: Simulate N sample proportions
"""
sample_proportions = simulate_sample_proportions(
    p=...,
    n=...,
    N=...
)
print(f"sample_proportions = {sample_proportions}")
"""


# plot_sampling_distribution: Plot a histogram. Supply both mean and sd to add a normal curve
"""
ax = plot_sampling_distribution(
    values=...,
    mean=None,
    sd=None,
    bins=20,
    ax=None
)
"""
