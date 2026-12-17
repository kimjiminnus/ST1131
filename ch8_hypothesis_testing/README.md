# ST1131 Topic 8 · Hypothesis testing

> [!IMPORTANT]
> - Both independent and paired t-tests **MUST** use the sample order stated in your hypotheses. For μ₁ − μ₂, pass group 1 as `sample_1` and group 2 as `sample_2`.
> - For paired samples, keep each pair in the same position in both samples. The function calculates `sample_1 - sample_2` for each pair.
> - `one_sample_t_test_from_stats()` always returns a two-sided confidence interval, even for a one-sided test.

| Test | Function |
|---|---|
| Population proportion p | `one_proportion_z_test` |
| Population mean μ, raw data | `one_sample_t_test` |
| Population mean μ, given x̄, n and s | `one_sample_t_test_from_stats` |
| Two independent samples | `independent_t_test` |
| Two dependent samples | `paired_t_test` |
| Equal variances | `equal_variance_test` |
| Normality | `qq_plot`, `shapiro_wilk_test` |

```python
import ch8_hypothesis_testing as ht
```

The z-test and t-tests print results and return dictionaries.

Use `verbose=False` to suppress printing.

## Population proportion

Check random sampling or randomisation and **n p₀(1 − p₀) ≥ 5**. Use p₀ from H₀ for the check.

```python
# Standard error, z statistic and p-value
# H₀: p = 0.5, H₁: p > 0.5
result = ht.one_proportion_z_test(
    p_hat=0.531,
    p_0=0.5,
    n=3889,
    alternative="greater",    # "greater", "less", "two-sided" (default)
    verbose=True              # default — prints SE, z statistic and p-value
)
```

## Population mean

Check random sampling or randomisation and approximate normality, especially for small samples.

The summary function gives a two-sided CI rounded to seven decimal places. Use `interval_decimals=None` for full precision.

```python
# t statistic, p-value, df and CI (raw observations)
result = ht.one_sample_t_test(
    sample,
    mu_0=38.8,
    alternative="two-sided",
    confidence_level=0.95,    # default
    verbose=True              # default — prints t statistic, p-value, df and CI
)

# Standard error, t statistic, p-value and CI (summary statistics)
result = ht.one_sample_t_test_from_stats(
    x_bar=3.208,
    mu_0=3.3,
    n=47,
    sample_std=0.506,
    alternative="two-sided",
    confidence_level=0.95,
    verbose=True              # default — prints SE, t statistic, p-value and CI
)
```

## Independent samples · Equal or unequal variances

`independent_t_test` automatically tests for equal variances. It uses the equal variances t-test if `variance_p > levene_alpha` and the unequal variances t-test otherwise.

```python
# p-value for equal variances
variance_p = ht.equal_variance_test(sample_1, sample_2)

# Independent t-test
result = ht.independent_t_test(
    sample_1,
    sample_2,
    alternative="two-sided",
    confidence_level=0.95,
    levene_alpha=0.05,        # default
    verbose=True              # default — prints variance test p-value, variance decision,
                              #           t statistic, p-value, df and CI
)
```

## Dependent samples · Paired t-test

Keep observations in matching order. Check normality of the differences (`sample_1 - sample_2`).

```python
# Paired samples: t statistic, p-value, df and CI
result = ht.paired_t_test(
    sample_1,
    sample_2,
    alternative="two-sided",
    confidence_level=0.95,
    verbose=True              # default — prints t statistic, p-value, df and CI
)
```

## QQ plot and Shapiro–Wilk test

For paired samples, use the pairwise differences as `sample`.

```python
# Normal QQ plot
ht.qq_plot(sample)

# Shapiro–Wilk statistic and p-value
result = ht.shapiro_wilk_test(
    sample,
    alpha=0.05,               # default
    verbose=True              # default — prints test statistic, p-value and decision
)
```

## Test statistic or p-value only

```python
# z statistic
z = ht.proportion_test_statistic(
    p_hat=0.531,
    p_0=0.5,
    n=3889
)

# p-value for the z statistic
p_value = ht.proportion_p_value(test_statistic=z, alternative="greater")

# t statistic
t = ht.mean_test_statistic(
    x_bar=3.208,
    mu_0=3.3,
    n=47,
    sample_std=0.506
)

# p-value for the t statistic
p_value = ht.mean_p_value(
    test_statistic=t,
    n=47,
    alternative="two-sided"
)
```

## Type I and Type II errors

Use only when the truth of H₀ is given or assumed. This helper runs a two-sided one-sample t-test.

The function prints the decision and returns the p-value. Set `null_is_true=False` when H₀ is assumed false.

```python
# p-value, decision on H₀ and error type
p_value = ht.classify_test_error(
    sample,
    mu_0=38.8,
    alpha=0.05,               # default
    null_is_true=True,
    verbose=True              # default — prints p-value, α, decision and error type
)
```
