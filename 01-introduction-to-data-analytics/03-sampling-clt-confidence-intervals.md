# Unit 1.5: The Sampling Funnel, Central Limit Theorem & Confidence Intervals

> **Syllabus Reference**: MSBTE Course Code **315326 (Data Analytics - Semester 5, K Scheme)**  
> **Target Learning Outcome (TLO 1.5)**:
> - Apply probability and non-probability sampling techniques, interpret sampling variation, evaluate the Central Limit Theorem (CLT), and calculate Confidence Intervals for population parameters.

---

## 1. The Sampling Funnel & Sampling Concepts

In data analytics, studying an entire population (a complete **Census**) is rarely feasible due to financial constraints, strict time deadlines, and operational limits. Instead, analysts inspect a representative subset called a **Sample** to make statistical inferences about the broader **Population**.

```
┌───────────────────────────────────────────────────────────────────────────┐
│ 1. Target Population                                                      │
│    • Complete group under study (e.g. 500,000 active banking users)      │
└─────────────────────────────────────┬─────────────────────────────────────┘
                                      ▼
┌───────────────────────────────────────────────────────────────────────────┐
│ 2. Sampling Frame                                                         │
│    • Accessible register/list of population elements (e.g. 350,000 emails)│
└─────────────────────────────────────┬─────────────────────────────────────┘
                                      ▼
┌───────────────────────────────────────────────────────────────────────────┐
│ 3. Selected Sample                                                        │
│    • Subset chosen via sampling technique (e.g. 2,000 selected IDs)      │
└─────────────────────────────────────┬─────────────────────────────────────┘
                                      ▼
┌───────────────────────────────────────────────────────────────────────────┐
│ 4. Analyzed Sample / Respondent Group                                     │
│    • Final cleaned data points after survey responses (e.g. 650 records) │
└───────────────────────────────────────────────────────────────────────────┘
```

### Key Statistical Terminology
- **Population Parameter ($\mu, \sigma, N$)**: A fixed numerical characteristic describing an entire population (e.g. Population Mean $\mu$).
- **Sample Statistic ($\bar{x}, s, n$)**: A sample value calculated from sample data used to estimate an unknown population parameter.

---

## 2. Comprehensive Sampling Techniques

Sampling techniques split into two primary methodologies: **Probability Sampling** and **Non-Probability Sampling**.

```
                            SAMPLING METHODOLOGIES
                                      │
            ┌─────────────────────────┴─────────────────────────┐
            ▼                                                   ▼
  Probability Sampling                                Non-Probability Sampling
 (Random & Unbiased Selection)                       (Subjective / Non-Random Selection)
            │                                                   │
  ┌─────────┼─────────┬─────────┐             ┌─────────┬───────┴───┬─────────┐
  ▼         ▼         ▼         ▼             ▼         ▼           ▼         ▼
Simple   Systematic Stratified Cluster    Convenience Quota    Judgmental Snowball
Random
```

---

### 2.1 Probability Sampling Techniques (Fair & Unbiased)
In probability sampling, every element in the sampling frame has a known, non-zero probability of selection, permitting formal statistical inference.

#### 1. Simple Random Sampling (SRS)
- **Mechanism**: Every member has an equal probability of selection.
- **Variations**:
  - *Sampling With Replacement (SWR)*: Selected item is returned to population before next draw.
  - *Sampling Without Replacement (SWOR)*: Selected item is removed from subsequent draws.
- **Example**: Generating random numbers using Python `np.random.choice()` or drawing lottery numbers from an urn.

#### 2. Systematic Sampling
- **Mechanism**: Selecting every $k^{\text{th}}$ element from an ordered list after starting at a random initial index $r$.
- **Interval Calculation Formula**:
  $$k = \left\lfloor \frac{N}{n} \right\rfloor$$
  *Where $N$ is population size and $n$ is target sample size.*
- **Example**: Selecting every $50^{\text{th}}$ transaction log from a web server stream.

#### 3. Stratified Random Sampling
- **Mechanism**: Dividing heterogeneous population into homogeneous non-overlapping subgroups (**Strata**) based on an attribute (e.g. Age, Income), then taking a simple random sample from *each* stratum.
- **Proportional Allocation Formula**:
  $$n_h = n \times \left( \frac{N_h}{N} \right)$$
  *Where $n_h$ is sample size for stratum $h$, $N_h$ is population size of stratum $h$, and $n$ is total sample size.*
- **Example**: Surveying a university of 10,000 students (6,000 Undergrad, 3,000 Postgrad, 1,000 PhD) by sampling exactly 60 Undergrads, 30 Postgrads, and 10 PhDs.

#### 4. Cluster Sampling
- **Mechanism**: Dividing population into naturally occurring geographic or organizational groups (**Clusters**), randomly selecting a subset of *entire clusters*, and sampling elements within chosen clusters.
- **Single-Stage Cluster**: Surveying *all* elements in selected clusters.
- **Two-Stage Cluster**: Randomly sampling elements *within* selected clusters.

---

### 2.2 Stratified vs. Cluster Sampling Comparison Matrix

| Feature | Stratified Sampling | Cluster Sampling |
| :--- | :--- | :--- |
| **Subgroup Homogeneity** | Within-stratum is **Homogeneous** (similar). | Within-cluster is **Heterogeneous** (diverse). |
| **Across Subgroups** | Between-strata is **Heterogeneous** (different). | Between-clusters is **Homogeneous** (similar). |
| **Selection Unit** | Random elements selected from **ALL** strata. | Entire **SELECTED CLUSTERS** are sampled. |
| **Primary Goal** | Maximizes precision and reduces variance. | Reduces data collection costs & logistical complexity. |

---

### 2.3 Non-Probability Sampling Techniques (Subjective)
In non-probability sampling, element selection probabilities are unknown, introducing potential selection bias.

- **Convenience Sampling**: Selecting easily accessible subjects (e.g. interviewing people in a company cafeteria).
- **Quota Sampling**: Setting non-random demographic quotas (e.g. stopping 50 males and 50 females in a shopping mall).
- **Judgmental / Purposive Sampling**: Researcher hand-picks experts based on subjective criteria (e.g. interviewing senior security architects).
- **Snowball Sampling**: Initial participants recruit contacts (ideal for hidden or rare populations like cybersecurity whistleblowers).

---

## 3. Sampling Variation & Error Analysis

No sample perfectly reflects its target population. The discrepancy between a sample statistic and its corresponding population parameter is called **Error**.

$$\text{Total Error} = \text{Sampling Error} + \text{Non-Sampling Error}$$

```
                                  DATA ERRORS
                                       │
            ┌──────────────────────────┴──────────────────────────┐
            ▼                                                     ▼
     Sampling Error                                      Non-Sampling Error
(Natural statistical variation)                    (Human, systemic & design flaws)
            │                                                     │
            ▼                                       ┌─────────────┼─────────────┐
  Shrinks as sample size                            ▼             ▼             ▼
   $n$ increases ($SE \propto \frac{1}{\sqrt{n}}$) Selection   Non-Response Measurement
                                                  Bias          Bias          Bias
```

### 3.1 Sampling Error
- **Definition**: The inherent, unavoidable statistical deviation between a sample statistic ($\bar{x}$) and the true population parameter ($\mu$) caused by sampling randomness.
- **Mitigation**: Can be systematically reduced by increasing sample size $n$.

### 3.2 Non-Sampling Errors (Systemic Flaws)
Non-sampling errors occur due to human mistakes, flawed data collection instruments, or bad survey design. *Increasing sample size does NOT eliminate non-sampling error.*

1. **Selection / Coverage Bias**: Sampling frame excludes key demographic groups.
2. **Non-Response Bias**: Selected individuals refuse or fail to respond.
3. **Measurement / Response Bias**: Poorly worded, leading, or ambiguous questions push respondents toward untruthful answers.

---

## 4. The Central Limit Theorem (CLT)

The **Central Limit Theorem (CLT)** is the foundational theorem of statistical inference.

### 4.1 Formal Statement of CLT
Given a population with any arbitrary distribution (skewed, uniform, bimodal, or discrete) with population mean $\mu$ and finite population variance $\sigma^2$:

If independent random samples of size $n$ are repeatedly drawn from this population, then as $n \to \infty$ (practically $n \ge 30$), the **Sampling Distribution of the Sample Means** ($\bar{X}$) approaches a **Normal Distribution**:

$$\bar{X} \sim N\left(\mu, \frac{\sigma^2}{n}\right)$$

```
  Original Non-Normal Population Distribution (Uniform / Skewed)
  
       ██████████████████████████████
  ─────██████████████████████████████───────► (Not Bell-Shaped!)
  
                       │
                       │ Draw repeated random samples of size n >= 30
                       │ Plot distribution of sample means (X̄)
                       ▼
                       
  Sampling Distribution of Sample Means (Always Normal!)
  
                       ▲
                      / \
                     /   \
                    /     \
                   /       \
  ────────────────┴─────────┴───────────────►
                      μ_xbar = μ
```

---

### 4.2 Key Properties of the Sampling Distribution
1. **Mean of Sample Means ($\mu_{\bar{x}}$)**:
   $$\mu_{\bar{x}} = \mu$$
2. **Standard Error of the Mean ($SE$ or $\sigma_{\bar{x}}$)**:
   $$\text{SE} = \sigma_{\bar{x}} = \frac{\sigma}{\sqrt{n}}$$
3. **Z-Score Transformation for Sample Means**:
   $$Z = \frac{\bar{x} - \mu}{\frac{\sigma}{\sqrt{n}}}$$

---

### 4.3 Step-by-Step Worked Numerical Problem: CLT Z-Score

#### Problem Statement
A manufacturing line produces steel bolts with a mean length $\mu = 100\text{ mm}$ and standard deviation $\sigma = 10\text{ mm}$. A quality audit samples $n = 100$ bolts. What is the probability that the sample mean length $\bar{x}$ exceeds $101.5\text{ mm}$?

#### Solution
1. **Verify CLT Conditions**: $n = 100 \ge 30$, so the sampling distribution of $\bar{X}$ is Normal.
2. **Calculate Standard Error ($SE$)**:
   $$\text{SE} = \frac{\sigma}{\sqrt{n}} = \frac{10}{\sqrt{100}} = \frac{10}{10} = 1.0\text{ mm}$$
3. **Compute Z-Score**:
   $$Z = \frac{\bar{x} - \mu}{\text{SE}} = \frac{101.5 - 100.0}{1.0} = \mathbf{+1.50}$$
4. **Determine Probability using Standard Normal Table**:
   - $P(Z < 1.50) = 0.9332$
   - $P(\bar{x} > 101.5) = P(Z > 1.50) = 1 - 0.9332 = \mathbf{0.0668 \text{ (or } 6.68\%)}$
5. **Conclusion**: There is a **6.68% probability** that a random sample of 100 bolts will have a mean length exceeding 101.5 mm.

---

## 5. Confidence Intervals (Point Estimates vs. Range Estimates)

- **Point Estimate**: A single numerical sample statistic (e.g. $\bar{x} = 25.4$) used as an estimate for population mean $\mu$.
- **Interval Estimate (Confidence Interval)**: A range of numbers bounded by a lower and upper limit, within which the true population parameter is expected to lie with a specified **Confidence Level** ($1 - \alpha$).

```
                         CONFIDENCE INTERVAL STRUCTURE
                         
                  Lower Limit       Sample Mean (x̄)       Upper Limit
                       ├──────────────────┼──────────────────┤
                       │◄─ Margin Error ─►│◄─ Margin Error ─►│
```

---

### 5.1 Confidence Interval Formula (Known $\sigma$ or $n \ge 30$)

$$\text{CI} = \bar{x} \pm Z_{\alpha/2} \times \left( \frac{\sigma}{\sqrt{n}} \right)$$

$$\text{Margin of Error (ME)} = Z_{\alpha/2} \times \left( \frac{\sigma}{\sqrt{n}} \right)$$

#### Critical Z-Values Lookup Table

| Confidence Level ($1 - \alpha$) | Significance Level ($\alpha$) | Critical Value ($Z_{\alpha/2}$) |
| :---: | :---: | :---: |
| **90%** | 0.10 | **1.645** |
| **95%** | 0.05 | **1.960** |
| **99%** | 0.01 | **2.576** |

---

### 5.2 Step-by-Step Worked Numerical Problem: Confidence Interval

#### Problem Statement
An e-commerce company samples $n = 64$ customer delivery sessions. The sample mean delivery time is $\bar{x} = 45\text{ minutes}$ with a population standard deviation $\sigma = 8\text{ minutes}$. Calculate a **95% Confidence Interval** for the true average delivery time.

#### Solution
1. **Identify Given Variables**:
   - $\bar{x} = 45$
   - $\sigma = 8$
   - $n = 64$
   - 95% Confidence $\rightarrow Z_{0.025} = 1.96$

2. **Calculate Standard Error ($SE$)**:
   $$\text{SE} = \frac{\sigma}{\sqrt{n}} = \frac{8}{\sqrt{64}} = \frac{8}{8} = 1.0\text{ minute}$$

3. **Calculate Margin of Error ($ME$)**:
   $$\text{ME} = Z_{\alpha/2} \times \text{SE} = 1.96 \times 1.0 = \mathbf{1.96\text{ minutes}}$$

4. **Calculate Bounds**:
   - $\text{Lower Bound} = \bar{x} - \text{ME} = 45 - 1.96 = \mathbf{43.04\text{ minutes}}$
   - $\text{Upper Bound} = \bar{x} + \text{ME} = 45 + 1.96 = \mathbf{46.96\text{ minutes}}$

5. **Interpretation**:
   *"We are 95% confident that the true population mean delivery time for all customers lies between 43.04 minutes and 46.96 minutes."*

---

## 6. Python Code: CLT Simulation & Confidence Intervals

This script simulates 1,000 random samples from a heavily skewed exponential distribution to demonstrate the Central Limit Theorem visually and compute confidence intervals.

```python
import numpy as np
import scipy.stats as stats

# 1. Setup non-normal skewed population (Exponential distribution)
np.random.seed(42)
population = np.random.exponential(scale=10, size=100000)

print(f"Population Mean (True mu): {np.mean(population):.2f}")
print(f"Population Std Dev (True sigma): {np.std(population):.2f}")

# 2. Simulate CLT: Draw 1,000 random samples of size n=50
sample_size = 50
num_samples = 1000
sample_means = []

for _ in range(num_samples):
    sample = np.random.choice(population, size=sample_size, replace=False)
    sample_means.append(np.mean(sample))

sample_means = np.array(sample_means)

print("\n--- CLT SIMULATION RESULTS (n=50) ---")
print(f"Mean of Sample Means: {np.mean(sample_means):.2f} (Matches True mu)")
print(f"Theoretical SE (sigma / sqrt(n)): {np.std(population) / np.sqrt(sample_size):.2f}")
print(f"Simulated Empirical SE:          {np.std(sample_means):.2f}")

# 3. Calculate 95% Confidence Interval for one sample
sample_1 = np.random.choice(population, size=64, replace=False)
x_bar = np.mean(sample_1)
s = np.std(sample_1, ddof=1)
n = len(sample_1)

se = s / np.sqrt(n)
z_crit = stats.norm.ppf(0.975) # 1.96 for 95% CI
me = z_crit * se

ci_lower = x_bar - me
ci_upper = x_bar + me

print(f"\n--- 95% CONFIDENCE INTERVAL (Sample n=64) ---")
print(f"Sample Mean (x_bar): {x_bar:.2f}")
print(f"Margin of Error:     {me:.2f}")
print(f"95% CI Bounds:       ({ci_lower:.2f}, {ci_upper:.2f})")
```

---

## 7. MSBTE Exam Practice Questions & Model Answers

### Question 1 (4 Marks): Differentiate between Stratified Sampling and Cluster Sampling.
**Model Answer**:
1. **Subgroup Homogeneity**: Stratified sampling requires elements within each stratum to be homogeneous (similar), while Cluster sampling requires elements within each cluster to be heterogeneous (diverse).
2. **Selection Mechanism**: In Stratified sampling, random elements are drawn from *all* strata. In Cluster sampling, entire clusters are selected at random.
3. **Primary Objective**: Stratified sampling aims to increase precision and minimize sampling error. Cluster sampling aims to reduce cost and logistical complexity.

### Question 2 (4 Marks): State the Central Limit Theorem and explain its importance.
**Model Answer**:
- **Statement**: The Central Limit Theorem states that for any independent population with mean $\mu$ and variance $\sigma^2$, as sample size $n$ increases ($n \ge 30$), the sampling distribution of sample means ($\bar{X}$) approaches a Normal distribution with mean $\mu$ and standard error $\frac{\sigma}{\sqrt{n}}$, regardless of the underlying population shape.
- **Importance**: CLT enables statistical inference, hypothesis testing, and confidence interval calculations on real-world datasets without needing the population to be normally distributed.

---

## Summary Checklist

- [x] Internalized the **Sampling Funnel**: Target Population $\rightarrow$ Sampling Frame $\rightarrow$ Selected Sample $\rightarrow$ Analyzed Sample.
- [x] Evaluated **Probability Sampling** (SRS, Systematic, Stratified, Cluster) vs **Non-Probability Sampling** (Convenience, Quota, Judgmental, Snowball).
- [x] Analyzed **Sampling Error** vs **Non-Sampling Error** (Selection, Non-response, Measurement bias).
- [x] Formulated **Central Limit Theorem (CLT)** equations and computed Standard Error ($SE = \frac{\sigma}{\sqrt{n}}$).
- [x] Calculated point estimates, margin of error, and **Confidence Intervals**: $\bar{x} \pm Z_{\alpha/2} \left(\frac{\sigma}{\sqrt{n}}\right)$.
