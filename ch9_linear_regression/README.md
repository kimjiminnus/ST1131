# ST1131 Topic 9 · Linear regression

> [!IMPORTANT]
> - `predict_mean()` gives a confidence interval for the **mean response**. It does not give a prediction interval for an individual observation.
> - If you transform the response, predictions and confidence limits stay on the transformed scale.
> - For `cooks_distance()`, keep each observation’s original unique index. You can reorder rows after fitting, but avoid `reset_index(drop=True)` after sorting or filtering.

| Task | Function |
|---|---|
| Fit a model by ordinary least squares (OLS) | `fit_ols` |
| Confidence intervals for coefficients | `coefficient_ci` |
| Estimate the mean response | `predict_mean` |
| Overall significance of the model | `overall_f_test` |
| Significance of individual coefficients | `coefficient_t_test` |
| Check model assumptions | `plot_residual_diagnostics` |
| Identify outliers and influential points | `cooks_distance` |

```python
from pathlib import Path
import pandas as pd
import ch9_linear_regression as lr
```

## Fit a model

`fit_ols` prints results and returns the fitted model. Set `verbose=False` to suppress printing. With `return_summary=True`, unpack simple LR as `model, b0, b1, residuals, statistics` and multiple LR as `multiple, coefficients, residuals, statistics`. Use `predictors=[]` for the intercept-only model.

```python
# Simple linear regression (SLR)
model = lr.fit_ols(
    predictors="X1",
    response="y",
    data=df,
    verbose=True  # default
)

# Multiple linear regression (MLR)
multiple = lr.fit_ols(
    predictors=["X1", "X2"],
    response="y",
    data=df,
    return_summary=False,  # default
    verbose=True
)
```

| Retrieve | Python |
|---|---|
| Estimated intercept and slopes | `model.params` |
| Fitted values Ŷ and raw residuals Y − Ŷ | `model.fittedvalues`, `model.resid` |
| Coefficient of determination R² | `model.rsquared` |
| Adjusted R² for the multiple LR model | `multiple.rsquared_adj` |
| Residual standard error for the multiple LR model | `multiple.mse_resid ** 0.5` |

## Quick reference for `predictors`

In `lr.fit_ols()`, `X1` and `X2` are numerical, `X3` is coded 0 or 1, and `X4` and `X5` are categorical.

| Explanatory variables | `predictors` input |
|---|---|
| Intercept only | `[]` |
| One numerical variable | `"X1"` |
| Multiple numerical variables | `["X1", "X2"]` |
| Existing indicator variable (0 or 1) | `"X3"` |
| Indicator variables for two or more categories | `"C(X4)"` |
| Specify the reference group | `"C(X4, Treatment('Group B'))"` |
| Numerical and categorical variables | `["X1", "C(X4)"]` |
| No intercept | `"X1 - 1"` |

### Interaction terms

| Terms included | `predictors` input |
|---|---|
| Interaction only | `"X1:X2"` |
| Both numerical variables and their interaction | `"X1 * X2"` |
| Numerical variable, indicators and their interaction | `"X1 * C(X4)"` |
| Two categorical variables and their interaction | `"C(X4) * C(X5)"` |
| Transformed variable, indicators and their interaction | `"np.log(X1) * C(X4)"` |

### Transformations and higher order terms

| Transformation of the response variable | `response` input |
|---|---|
| Natural logarithm | `"np.log(y)"` |
| Square root | `"np.sqrt(y)"` |
| Reciprocal | `"I(1 / y)"` |

| Higher order terms for the explanatory variable | `predictors` input |
|---|---|
| Quadratic model | `["X1", "I(X1**2)"]` |
| Cubic model | `["X1", "I(X1**2)", "I(X1**3)"]` |

## Confidence intervals and mean response

Supply original variable values to `predict_mean()`. Python applies transformations and creates indicator variables and interaction terms automatically.

`predict_mean` returns a table with `mean`, `mean_ci_lower` and `mean_ci_upper`. The CI is for the **mean response**. Avoid extrapolation beyond the observed range.

```python
# CI for the slope
limits = lr.coefficient_ci(model, confidence_level=0.95)  # default
print(limits.loc["X1"])

# SLR: one estimate for each value of X
print(lr.predict_mean(
    model,
    new_data=[20, 40],
    confidence_level=0.95
))

# MLR: supply a value for each explanatory variable
print(lr.predict_mean(multiple, {"X1": [20], "X2": [30000]}))
```

## F-test and t-tests

```python
lr.overall_f_test(
    multiple,
    verbose=True
)
lr.coefficient_t_test(
    multiple,
    verbose=True
)
```

Both functions print results. Set `return_dic=True` to also return a dictionary. Use `verbose=False` to suppress printing. Replace `multiple` with `model` for simple LR and select a coefficient in that model.

## Regression diagnostics

Check random sampling or randomisation, linearity, constant variance and normality of the errors.

`cooks_distance()` matches observations by index. Use a unique index before fitting and keep every fitted observation with its original index. You can sort the rows afterwards. Resetting the index after sorting can assign results to the wrong observations.

`return_data=True` returns a copy in model row order with `SR` and `Cooks` columns. Set `plot=True` for the Cook’s distance plot.

```python
lr.plot_residual_diagnostics(model, data=None)  # default
lr.cooks_distance(
    model,
    df,
    return_data=False,  # default
    plot=False,         # default
    verbose=True
)
```

| Check | What to look for |
|---|---|
| Standardised residuals (SR) against fitted values and explanatory variables | Random scatter around zero with roughly constant spread |
| Histogram and QQ plot of SR | Approximately bell-shaped histogram and points close to a straight line |
| Possible outlier | SR below −3 or above 3 |
| Possible influential point | Cook’s distance above 1 |