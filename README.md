# Overview

This codebase provides helper functions to simplify the many new functions you will need to learn for the coding-intensive 2nd part of ST1131.

You are assumed to have grasped ST1131 content sufficiently as well as knowledge in Python(numpy, pandas, sklearn, etc...)

If you have any suggestions on improvements/additions to the repo, you're always welcome to make a pull request!

Pls do not try them out the day before the exam atp js use the lecture codes.

Have fun with this class lol

# Chapters Included

| Chapter | Example function | What it prints |
|---|---|---|
| [6 · Sampling distributions](ch6_sampling_distributions/README.md) | `sampling_dist_mean` | Mean, variance and standard deviation of X̄ |
| [7 · Confidence intervals](ch7_confidence_intervals/README.md) | `mean_ci` | Point estimate, multiplier, standard error, margin of error, confidence interval and width |
| [8 · Hypothesis testing](ch8_hypothesis_testing/README.md) | `one_sample_t_test` | t statistic, p-value, degrees of freedom and confidence interval |
| [9 · Linear regression](ch9_linear_regression/README.md) | `fit_ols` | Fitted equation, coefficient estimates and tests, residual standard error, degrees of freedom, R², adjusted R² and F-test |

## Project setup and dependencies

The helpers were tested with Python 3.11.4. From the `ST1131` project root, activate your virtual environment and install the packages in [requirements.txt](requirements.txt).

```bash
python -m pip install -r requirements.txt
```

- For Jupyter, select the kernel that uses the same virtual environment.
- Keep the project folders together. Chapters 6 and 8 import helper functions from Chapter 7.
- Check the statistical assumptions for your data before interpreting the results.

## Getting started

The run/ directory helps you get straight to function implementation.

Each subdirectory contains a python file and a Jupyter Notebook which have imported the chapter’s functions and includes a template for each one.

| Chapter | Python | Jupyter Notebook |
|---|---|---|
| 6 · Sampling distributions | [ch6.py](run/ch6/ch6.py) | [ch6.ipynb](run/ch6/ch6.ipynb) |
| 7 · Confidence intervals | [ch7.py](run/ch7/ch7.py) | [ch7.ipynb](run/ch7/ch7.ipynb) |
| 8 · Hypothesis testing | [ch8.py](run/ch8/ch8.py) | [ch8.ipynb](run/ch8/ch8.ipynb) |
| 9 · Linear regression | [ch9.py](run/ch9/ch9.py) | [ch9.ipynb](run/ch9/ch9.ipynb) |

### Python (`.py`)

1. Find the function by name, and choose `# VERBOSE` or `# NO VERBOSE` if applicable.
2. Copy the chosen code to the end of the script, outside the triple quotes (`"""`).
3. Replace each `...` with your input and run the script.
4. It is recommended to collapse all blocks of unused code.
5. All return values have been stated for your convenience.

### Jupyter Notebook (`.ipynb`)

1. Run the first two cells to import the libraries and chapter functions.
2. Find the function’s cell. If it has two versions, copy the one you want into a new code cell.
3. Replace each `...` with your input and run the cell.

### Directory outline

```text
ST1131/
├── README.md
├── ch6_sampling_distributions/
├── ch7_confidence_intervals/
├── ch8_hypothesis_testing/
├── ch9_linear_regression/
└── run/
    ├── ch6/
    │   ├── ch6.py
    │   └── ch6.ipynb
    ├── ch7/
    │   ├── ch7.py
    │   └── ch7.ipynb
    ├── ch8/
    │   ├── ch8.py
    │   └── ch8.ipynb
    └── ch9/
        ├── ch9.py
        └── ch9.ipynb
```

## Printing and saving results

Assign the return value to a variable to reuse it. The `# VERBOSE` template prints results automatically. The `# NO VERBOSE` template uses `print()` so you can choose which values to display.

| Setting | Effect |
|---|---|
| `verbose=True` (default where supported) | Print results and return the usual values. |
| `verbose=False` | Suppress printing and return the same values. |
| `return_summary=False` (default for `fit_ols`) | Return the fitted model alone. |
| `return_summary=True` | Return the fitted model and summary dictionaries. Printing still depends on `verbose`. |

## Unpacking `fit_ols`

| Inputs | Variables on the left of `=` |
|---|---|
| `return_summary=False` | `model` |
| `return_summary=True` with `predictors="hours"` | `model, b0, b1, residuals, statistics` |
| `return_summary=True` with a list of predictors | `model, coefficients, residuals, statistics` |

For a list of predictors, access the slope for study hours with `coefficients["hours"]["estimate"]`. Each coefficient dictionary contains `estimate`, `standard_error`, `t_value` and `p_value`.

# Important notes

## Chapter 8 · Hypothesis testing

- Both independent and paired t-tests **MUST** use the sample order stated in your hypotheses. For μ₁ − μ₂, pass group 1 as `sample_1` and group 2 as `sample_2`.
- For paired samples, keep each pair in the same position in both samples. The function calculates `sample_1 - sample_2` for each pair.
- `one_sample_t_test_from_stats()` always returns a two-sided confidence interval, even for a one-sided test.

## Chapter 9 · Linear regression

- `predict_mean()` gives a confidence interval for the **mean response**. It does not give a prediction interval for an individual observation.
- If you transform the response, predictions and confidence limits stay on the transformed scale.

For `cooks_distance()`, keep each observation’s original unique index. You can reorder rows after fitting, but avoid `reset_index(drop=True)` after sorting or filtering.
