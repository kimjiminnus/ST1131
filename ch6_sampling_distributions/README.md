# ST1131 Topic 6 · Sampling distributions

```python
import numpy as np
import ch6_sampling_distributions as sd
```

| Find | Sample mean X̄ | Sample proportion p̂ |
|---|---|---|
| Mean, variance and standard deviation | `sampling_dist_mean` | `sampling_dist_proportion` |
| Probability | `mean_probability` | `proportion_probability` |
| Simulated values | `simulate_sample_means` | `simulate_sample_proportions` |
| Minimum sample size given a maximum SE | `min_sample_size_se` | — |
| Check n p(1 − p) ≥ 5 | — | `normal_approximation` |
| Histogram and normal curve | `plot_sampling_distribution` | `plot_sampling_distribution` |

`n` = size of each sample. `N` = number of samples. Use `sigma` for the population standard deviation σ and `p` for the population proportion.

## Sampling distribution of X̄ and p̂

Both functions print results and return a dictionary with keys `"mean"`, `"variance"` and `"sd"`. Set `verbose=False` to suppress printing.

```python
# Sample mean
marks = sd.sampling_dist_mean(
    mu=70,
    sigma=10,
    n=12,
    verbose=True  # default — prints mean, variance and standard deviation
)

# Sample proportion
votes = sd.sampling_dist_proportion(
    p=0.531,
    n=3889,
    verbose=True
)
```

## Probabilities

| Find | Arguments |
|---|---|
| At most b | `upper=b` |
| At least a | `lower=a` |
| Between a and b | `lower=a, upper=b` |

For X̄, use a normal population or a sufficiently large sample for the Central Limit Theorem (CLT). For p̂, the function checks **n p(1 − p) ≥ 5** and uses the normal approximation without a continuity correction.

```python
# Tutorial 6 Q1: P(p̂ ≤ 0.60)
print(sd.proportion_probability(
    p=0.7,
    n=50,
    upper=0.60
))

# Q2: normal approximation check and P(p̂ ≥ 0.05)
valid = sd.normal_approximation(
    p=0.04,
    n=500,
    verbose=True  # prints np(1-p) and returns True or False
)
print(sd.proportion_probability(
    p=0.04,
    n=500,
    lower=0.05
))

# Q4: P(X̄ > 3.5)
print(sd.mean_probability(
    mu=2.8,
    sigma=2.1,
    n=45,
    lower=3.5
))
```

## Minimum sample size for X̄

```python
# Tutorial 6 Q5: standard error at most 0.1
n_min = sd.min_sample_size_se(
    sigma=np.sqrt(35 / 12),
    max_se=0.1,
    round_up=True  # default — returns 292
)
```

Set `round_up=False` for the unrounded calculation.

## Simulate sample means and sample proportions

Each function returns a NumPy array of length `N`. Use `np.random.seed()` before a simulation to reproduce the same samples.

```python
# Normal population
np.random.seed(42)
x_bar = sd.simulate_sample_means(
    n=45,
    N=1000,
    distribution="normal",  # default
    mu=2.8,
    sigma=2.1
)

# Simulated mean, standard deviation and proportion above 3.5
print(x_bar.mean(), x_bar.std(ddof=1))
print(np.mean(x_bar > 3.5))

# Sample proportions
np.random.seed(3889)
p_hat = sd.simulate_sample_proportions(
    p=0.531,
    n=3889,
    N=10000
)
```

| Population | `distribution` | Other inputs for `simulate_sample_means` |
|---|---|---|
| Normal | `"normal"` | `mu=70, sigma=10` |
| Exponential | `"exponential"` | `mu=5000` (population mean) |
| Fair six-sided die | `"die"` | None |
| Given population | `"population"` | `population=values` (sample with replacement) |

## Histogram and normal curve

Supply the mean and standard deviation of the **sampling distribution** for the normal curve. Omit both for a histogram only.

```python
# Sample proportions from the simulation above
votes = sd.sampling_dist_proportion(p=0.531, n=3889)
ax = sd.plot_sampling_distribution(
    p_hat,
    mean=votes["mean"],
    sd=votes["sd"],
    bins=30
)
```

### Compare different sample sizes n

```python
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(13, 4), sharex=True)
for ax, n in zip(axes, [1, 5, 30]):
    np.random.seed(0)  # Match Tutorial 6 Q5 for each sample size
    means = sd.simulate_sample_means(
        n=n,
        N=5000,
        distribution="die"
    )
    sd.plot_sampling_distribution(
        means,
        bins=20,  # default
        ax=ax
    )
    ax.set_title(f"n = {n}")
plt.tight_layout()
plt.show()
```

To compare different numbers of samples, keep `n` fixed and vary `N`.
