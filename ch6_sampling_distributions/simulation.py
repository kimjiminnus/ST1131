import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm


def simulate_sample_means(n, N, distribution="normal", mu=None, sigma=None, population=None):
    """Draw N independent samples of size n and return their means."""
    if n <= 0 or N <= 0:
        raise ValueError("Use positive values for n and N.")

    # Each row is one sample. Each column is one observation in that sample.
    if distribution == "normal":
        samples = np.random.normal(mu, sigma, size=(N, n))
    elif distribution == "exponential":
        samples = np.random.exponential(scale=mu, size=(N, n))
    elif distribution == "die":
        samples = np.random.randint(1, 7, size=(N, n))
    elif distribution == "population":
        samples = np.random.choice(population, size=(N, n), replace=True)
    else:
        raise ValueError("Use 'normal', 'exponential', 'die' or 'population'.")

    sample_means = samples.mean(axis=1)
    return sample_means


def simulate_sample_proportions(p, n, N):
    """Draw N counts of successes and divide each count by the sample size."""
    if n <= 0 or N <= 0:
        raise ValueError("Use positive values for n and N.")
    successes = np.random.binomial(n, p, size=N)
    sample_proportions = successes / n
    return sample_proportions


def plot_sampling_distribution(values, mean=None, sd=None, bins=20, ax=None):
    """Plot a histogram. Supply the theoretical mean and SD to add a normal curve."""
    if (mean is None) != (sd is None):
        raise ValueError("Supply both mean and sd for the normal curve.")

    if sd is not None and sd <= 0:
        raise ValueError("A normal curve requires a positive standard deviation.")

    # Pass an axis from plt.subplots to compare histograms side by side.
    separate_plot = ax is None
    if separate_plot:
        fig, ax = plt.subplots()

    ax.hist(values, bins=bins, density=True, color="skyblue", edgecolor="black")
    ax.set_xlabel("Sample statistic")
    ax.set_ylabel("Density")
    ax.set_title("Sampling distribution")

    if mean is not None:
        x = np.linspace(min(values), max(values), 400)
        y = norm.pdf(x, loc=mean, scale=sd)
        ax.plot(x, y, color="black", linewidth=2, label="Normal curve")
        ax.legend()

    if separate_plot:
        plt.tight_layout()
        plt.show()
    return ax
