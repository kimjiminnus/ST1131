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

Assign the return value to a variable to reuse it. The `# VERBOSE` template prints results automatically. The `# NO VERBOSE` template uses `print()` so you can choose which values to display.

| Setting | Effect |
|---|---|
| `verbose=True` (default where supported) | Print results and return the usual values. |
| `verbose=False` | Suppress printing and return the same values. |
| `return_summary=False` (default for `fit_ols`) | Return the fitted model alone. |
| `return_summary=True` | Return the fitted model and summary dictionaries. Printing still depends on `verbose`. |

## Final remarks

If you have any suggestions on improvements/additions to the repo, you're always welcome to make a pull request!

Pls do not try them out the day before the exam atp js use the lecture codes lol
