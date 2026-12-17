"""OLS fitting, inference, prediction, and diagnostics."""

from .diagnostics import cooks_distance, plot_residual_diagnostics
from .inference import coefficient_ci, coefficient_t_test, overall_f_test
from .prediction import predict_mean
from .regression import fit_ols
