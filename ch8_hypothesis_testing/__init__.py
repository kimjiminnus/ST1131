"""Hypothesis tests for ST1131."""

from .errors import classify_test_error
from .mean import mean_p_value, mean_test_statistic, one_sample_t_test, one_sample_t_test_from_stats
from .normality import qq_plot, shapiro_wilk_test
from .proportion import one_proportion_z_test, proportion_p_value, proportion_test_statistic
from .two_samples import equal_variance_test, independent_t_test, paired_t_test
