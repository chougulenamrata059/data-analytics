"""
Unit 1 Practical Demo: Statistical Calculations & Central Limit Theorem Simulation
MSBTE Course 315326 - Data Analytics
"""

import math
import random

# ==========================================
# 1. CENTRAL TENDENCY & DISPERSED STATS
# ==========================================

def calculate_descriptive_stats(data):
    sorted_data = sorted(data)
    n = len(data)

    # Central Tendency
    mean_val = sum(data) / n

    if n % 2 == 1:
        median_val = sorted_data[n // 2]
    else:
        median_val = (sorted_data[(n // 2) - 1] + sorted_data[n // 2]) / 2.0

    counts = {}
    for x in data:
        counts[x] = counts.get(x, 0) + 1
    max_freq = max(counts.values())
    mode_vals = [k for k, v in counts.items() if v == max_freq]

    # Dispersion
    data_range = sorted_data[-1] - sorted_data[0]

    # Variance (Sample: divide by n - 1)
    variance_val = sum((x - mean_val) ** 2 for x in data) / (n - 1)
    std_dev_val = math.sqrt(variance_val)

    # Quartiles & IQR
    q1 = sorted_data[int(0.25 * n)]
    q3 = sorted_data[int(0.75 * n)]
    iqr_val = q3 - q1

    return {
        "count": n,
        "mean": round(mean_val, 2),
        "median": round(median_val, 2),
        "mode": mode_vals if len(mode_vals) < n else "No Mode",
        "range": round(data_range, 2),
        "iqr": round(iqr_val, 2),
        "sample_variance": round(variance_val, 2),
        "sample_std_dev": round(std_dev_val, 2)
    }

# ==========================================
# 2. CENTRAL LIMIT THEOREM (CLT) SIMULATION
# ==========================================

def simulate_clt(population, sample_size, num_samples=1000):
    """
    Draws `num_samples` random samples of size `sample_size` from population,
    calculates mean of each sample, and returns summary stats of sample means.
    """
    sample_means = []
    for _ in range(num_samples):
        sample = random.choices(population, k=sample_size)
        sample_means.append(sum(sample) / sample_size)
    
    mean_of_means = sum(sample_means) / len(sample_means)
    std_error = math.sqrt(sum((x - mean_of_means) ** 2 for x in sample_means) / (len(sample_means) - 1))
    return round(mean_of_means, 2), round(std_error, 2)

# ==========================================
# 3. CONFIDENCE INTERVAL CALCULATION
# ==========================================

def calculate_confidence_interval(mean_val, std_dev_val, n, confidence=0.95):
    # Critical Z-values
    z_table = {0.90: 1.645, 0.95: 1.960, 0.99: 2.576}
    z_critical = z_table.get(confidence, 1.960)
    
    margin_of_error = z_critical * (std_dev_val / math.sqrt(n))
    lower_bound = mean_val - margin_of_error
    upper_bound = mean_val + margin_of_error
    
    return round(lower_bound, 2), round(upper_bound, 2), round(margin_of_error, 2)


if __name__ == "__main__":
    print("=" * 60)
    print("UNIT 1: DESCRIPTIVE STATISTICS & CLT DEMO")
    print("=" * 60)

    # Sample dataset: Weekly coffee expenses of 10 students ($)
    coffee_expenses = [12, 15, 14, 16, 13, 45, 15, 18, 14, 15]
    stats = calculate_descriptive_stats(coffee_expenses)
    
    print("\n1. Summary Statistics for Coffee Expenses Dataset:")
    for k, v in stats.items():
        print(f"   - {k.capitalize()}: {v}")

    # Confidence Interval calculation
    ci_low, ci_high, me = calculate_confidence_interval(stats["mean"], stats["sample_std_dev"], stats["count"])
    print(f"\n2. 95% Confidence Interval for Mean Expense:")
    print(f"   - Margin of Error: +/- ${me}")
    print(f"   - 95% CI Range: [${ci_low}, ${ci_high}]")

    # CLT Simulation with highly skewed exponential population
    print("\n3. Central Limit Theorem Simulation:")
    skewed_pop = [random.expovariate(0.5) for _ in range(10000)]
    pop_mean = sum(skewed_pop) / len(skewed_pop)
    print(f"   - Skewed Population Mean: {pop_mean:.2f}")

    for n in [5, 15, 30, 100]:
        sample_mean, std_err = simulate_clt(skewed_pop, sample_size=n)
        print(f"   - Sample Size n={n:3d} -> Mean of Sample Means: {sample_mean:.2f}, Standard Error: {std_err:.2f}")

    print("\nDone! All calculations executed successfully.")
