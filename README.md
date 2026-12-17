# ST1131 · Introduction to Statistics and Statistical Computing

A collection of Python helper functions designed to simplify the coding-intensive second half of ST1131.

This guide assumes you understand the ST1131 concepts covered in each chapter and are familiar with Python, NumPy, pandas and scikit-learn.

| Chapter | Demo | Templates |
|---|---|---|
| [6 · Sampling distributions](ch6_sampling_distributions/README.md) | [View](run/ch6/demo.ipynb) | [Open](run/ch6/template.ipynb) |
| [7 · Confidence intervals](ch7_confidence_intervals/README.md) | [View](run/ch7/demo.ipynb) | [Open](run/ch7/template.ipynb) |
| [8 · Hypothesis testing](ch8_hypothesis_testing/README.md) | [View](run/ch8/demo.ipynb) | [Open](run/ch8/template.ipynb) |
| [9 · Linear regression](ch9_linear_regression/README.md) | [View](run/ch9/demo.ipynb) | [Open](run/ch9/template.ipynb) |

- **Chapter** — **Please read the individual chapter READMEs** for important notices and full function documentation.
- **Demo** — View worked examples and outputs. Update the CSV path to rerun locally.
- **Templates** — Choose a function and replace `...` with your inputs.

<details>
<summary>Directory outline</summary>

```text
ST1131/
├── README.md
├── ch6_sampling_distributions/
├── ch7_confidence_intervals/
├── ch8_hypothesis_testing/
├── ch9_linear_regression/
└── run/
    ├── ch6/
    │   ├── demo.ipynb
    │   └── template.ipynb
    ├── ch7/
    │   ├── demo.ipynb
    │   └── template.ipynb
    ├── ch8/
    │   ├── demo.ipynb
    │   └── template.ipynb
    └── ch9/
        ├── demo.ipynb
        └── template.ipynb
```

</details>

## Project setup and dependencies

The helpers were tested with Python 3.11.4. From the `ST1131` project root, activate your virtual environment and install the packages in [requirements.txt](requirements.txt). For Jupyter, select the kernel that uses the same virtual environment.

```bash
python -m pip install -r requirements.txt
```

## Printing and saving results

| Parameter | Description |
|---|---|
| `verbose=True` (default) | Automatically prints all results. |
| `verbose=False` | Suppresses automatic printing. |
| `return_summary=False` (default) | Returns only the fitted model. |
| `return_summary=True` | Returns the fitted model and summary dictionaries. |

> **Note:** Jupyter automatically displays the last unassigned expression in a cell. Assign the result to a variable or append `;` to suppress this display. This does not suppress the function's own `print()` statements.

- Templates use `verbose=True` where supported. Changing it to `False` does not affect the returned values.
- `return_summary` is exclusive to `fit_ols()` in Chapter 9.
- The templates list dictionary keys below each applicable call. Use the variable name and key shown, such as `test["p-value"]`. For nested dictionaries, replace `term` with a coefficient name, such as `"Intercept"`.

## Final remarks

If you have any suggestions on improvements/additions to the repo, you're always welcome to make a pull request!

Pls do not try them out the day before the exam atp js use the lecture codes lol
