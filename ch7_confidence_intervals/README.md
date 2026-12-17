# ST1131 Topic 7 · Confidence intervals

```python
import ch7_confidence_intervals as ci
```

| Find | Population proportion p | Population mean μ |
|---|---|---|
| Confidence interval | `proportion_ci` | `mean_ci` |
| Standard error | `proportion_se` | `mean_se` |
| Multiplier | `z_critical_value` | `t_critical_value` |
| Minimum sample size | `min_sample_size_proportion` | `min_sample_size_mean` |

## Confidence interval (CI)

Check for random sampling or randomisation. The functions leave the assumptions to you.

Set `verbose=False` to suppress printing.

Both functions print results and return a dictionary.

- **Proportion** — check n p̂(1 − p̂) ≥ 5.
- **Mean** — check for an approximately normal or symmetric distribution, especially for small n. Use the sample standard deviation s.

```python
# Population proportion
votes = ci.proportion_ci(
    p_hat=0.531,
    n=3889,
    confidence_level=0.95,  # default
    verbose=True            # default — prints confidence level, point estimate, SE,
                            #           multiplier, margin of error, CI and width
)

# Population mean
weights = ci.mean_ci(
    x_bar=3.208,
    sample_std=0.506,
    n=47,
    confidence_level=0.95,  # default
    verbose=True            # default — prints confidence level, point estimate, SE,
                            #           multiplier, margin of error, CI and width
)
```

## Standard errors and multipliers

Each function returns one number.

```python
# Population proportion
print(ci.proportion_se(p_hat=0.531, n=3889))
print(ci.z_critical_value(confidence_level=0.95))

# Population mean
print(ci.mean_se(sample_std=0.506, n=47))
print(ci.t_critical_value(n=47, confidence_level=0.95))  # df = 46
```

## Minimum sample size

Input the **full width D** (twice the margin of error) into the `width` parameter. Use `p=0.5` if p is unknown. Set `round_up=True` for the rounded-up whole number of observations.

```python
voters = ci.min_sample_size_proportion(
    multiplier=ci.z_critical_value(0.95),  # default for z_critical_value
    width=0.10,
    p=0.5,  # default
    round_up=False  # default
)
babies = ci.min_sample_size_mean(
    confidence_level=0.95,
    width=0.2,
    sample_std=0.5064,
    round_up=False  # default
)
```
