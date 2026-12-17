"""Residual and influence diagnostics."""

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm, probplot


def plot_residual_diagnostics(model, data=None):
    """Plot standardised residuals against fitted values and each explanatory variable."""
    influence = model.get_influence()
    sr = influence.resid_studentized_internal
    fitted = model.fittedvalues

    # Use the columns fitted by OLS, including indicators and interaction terms.
    predictors = []
    for i, name in enumerate(model.model.exog_names):
        if i != model.model.data.const_idx:
            predictors.append((name, model.model.exog[:, i]))

    n_plots = len(predictors) + 3
    n_rows = (n_plots + 1) // 2
    fig, axes = plt.subplots(n_rows, 2, figsize=(11, 4 * n_rows))
    axes = axes.ravel()

    axes[0].scatter(fitted, sr, color="tab:blue", alpha=0.6)
    axes[0].set_xlabel(r"Fitted values $\hat{Y}$")
    axes[0].set_title("SR against fitted values")

    for ax, (name, values) in zip(axes[1:], predictors):
        ax.scatter(values, sr, color="tab:blue", alpha=0.6)
        ax.set_xlabel(name)
        ax.set_title(f"SR against {name}")

    for ax in axes[:len(predictors) + 1]:
        ax.axhline(0, color="black", linestyle="--")
        ax.axhline(3, color="red", linestyle="--")
        ax.axhline(-3, color="red", linestyle="--")
        ax.set_ylabel("Standardized residuals")

    hist_ax, qq_ax = axes[len(predictors) + 1:n_plots]
    hist_ax.hist(sr, bins=20, density=True, color="tab:green", edgecolor="black")
    x_vals = np.linspace(-7, 6, 301)
    y_vals = norm.pdf(x_vals, loc=np.mean(sr), scale=np.std(sr, ddof=1))
    hist_ax.plot(x_vals, y_vals, color="red")
    hist_ax.set_xlabel("Standardized residuals")
    hist_ax.set_ylabel("Density")
    hist_ax.set_title("Histogram of SR")

    probplot(sr, plot=qq_ax)
    qq_ax.set_title("QQ plot of SR")

    for ax in axes[n_plots:]:
        fig.delaxes(ax)

    plt.tight_layout()
    plt.show()


def cooks_distance(model, data, return_data=False, plot=False, *, verbose=True):
    """Report outliers and influential rows without modifying the input frame."""
    influence = model.get_influence()
    cooks = influence.cooks_distance[0]
    sr = influence.resid_studentized_internal

    # Match each observation to its position when the model was fitted.
    row_labels = model.model.data.row_labels
    if not row_labels.is_unique or not data.index.is_unique:
        raise ValueError("Use a unique index for each observation before fitting the model.")
    if not row_labels.isin(data.index).all():
        raise ValueError("Include every observation used to fit the model with its original index.")

    results = data.loc[row_labels].copy()
    results["SR"] = sr
    results["Cooks"] = cooks

    if verbose:
        print("Outliers (|SR| > 3):")
        print(results.loc[np.abs(sr) > 3])
        print("Influential points (Cook's distance > 1):")
        print(results.loc[cooks > 1])
    if plot:
        plt.figure(figsize=(9, 4))
        plt.stem(results.index, cooks)
        plt.axhline(1, color="red", linestyle="--")
        plt.xlabel("Observation index")
        plt.ylabel("Cook's distance")
        plt.title("Cook's distance by observation")
        plt.tight_layout()
        plt.show()
    if return_data:
        return results
