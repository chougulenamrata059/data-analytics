# Unit 1.5: Sampling Funnel, Central Limit Theorem & Confidence Intervals

In the real world, you almost never have the time, money, or energy to survey every single person in a population. Imagine trying to interview all 10 million subscribers of a streaming service just to ask if they liked a new TV show!

Instead, data analysts select smart samples to infer truths about the entire population. This module breaks down the Sampling Funnel, Sampling Methods, the Central Limit Theorem (CLT), and Confidence Intervals.

---

## 1. The Sampling Funnel & Sampling Methods

The sampling funnel is the step-by-step process of narrowing down a massive population into a clean, representative group.

```
┌─────────────────────────────────────────────────────────┐
│ 1. Target Population                                    │ Everyone you care about (e.g. 50,000 festival attendees)
└───────────────────────────┬─────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────┐
│ 2. Sampling Frame                                       │ Accessible list (e.g. 20,000 ticket buyer emails)
└───────────────────────────┬─────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────┐
│ 3. Selected Sample                                      │ Group invited to survey (e.g. 1,000 randomly chosen emails)
└───────────────────────────┬─────────────────────────────┘
                            ▼
┌─────────────────────────────────────────────────────────┐
│ 4. Responded / Analyzed Sample                          │ Final respondents who completed survey (e.g. 350 people)
└─────────────────────────────────────────────────────────┘
```

---

### Sampling Techniques

Sampling methods split into two major camps: Probability Sampling and Non-Probability Sampling.

```
                           ┌────────────────────────┐
                           │    Sampling Methods    │
                           └───────────┬────────────┘
                                       │
            ┌──────────────────────────┴──────────────────────────┐
            ▼                                                     ▼
┌───────────────────────┐                             ┌───────────────────────┐
│ Probability Sampling  │                             │Non-Probability Sample │
│ (Random & Unbiased)   │                             │ (Convenience/Biased)  │
└───────────┬───────────┘                             └───────────┬───────────┘
            │                                                     │
 ┌──────────┼──────────┬──────────┐            ┌──────────┬───────┴──┬──────────┐
 ▼          ▼          ▼          ▼            ▼          ▼          ▼          ▼
Simple    Systematic Stratified Cluster     Convenience Judgmental  Quota    Snowball
```

#### A. Probability Sampling (Fair & Unbiased)
Every person has a known, non-zero probability of being selected.
* **Simple Random Sampling**: Pure random draw. (e.g. Drawing names out of a hat or using a Python script to pick 100 random ID numbers).
* **Systematic Sampling**: Picking every $k$-th person from a list. (e.g. Surveying every 10th person walking through a venue entrance).
* **Stratified Sampling**: Splitting the population into subgroups (strata) like age groups or subscription tiers, then taking random samples from each subgroup in proportion to its size.
* **Cluster Sampling**: Dividing population into geographical clusters (e.g. city neighborhoods), picking 3 clusters at random, and surveying everyone inside those chosen clusters.

#### B. Non-Probability Sampling (Quick & Subjective)
Selection relies on convenience or subjective choices.
* **Convenience Sampling**: Surveying whoever happens to be near you. (e.g. Asking people in your immediate breakroom what their favorite movie is).
* **Quota Sampling**: Filling predefined quotas without random picks. (e.g. Stopping 20 men and 20 women in a hallway).
* **Snowball Sampling**: Participants invite their friends. (Great for niche communities like rare shoe collectors or indie game developers).

---

## 2. Sampling Errors vs. Non-Sampling Errors

No sample matches its population 100% perfectly. That gap is called **Sampling Variation**.

* **Sampling Error**: Natural statistical variation caused by looking at a sample instead of the whole crowd. You can easily shrink sampling error by picking a larger sample size ($n$).
* **Non-Sampling Error**: Mistakes in survey design, biased questions, or dishonest answers. Increasing your sample size will NOT fix non-sampling error!

> ⚠️ **Warning**: If your survey asks a loaded question ("Don't you agree our app is amazing?"), interviewing 500,000 people just gives you 500,000 biased answers.

---

## 3. The Central Limit Theorem (CLT): The Statistical Magic Trick

The Central Limit Theorem is one of the most remarkable discoveries in mathematics.

### What CLT States

No matter how weird, skewed, or ugly your original population distribution looks, if you take repeated random samples of size $n \ge 30$ and plot their sample means ($\bar{x}$), the distribution of those sample means will ALWAYS form a smooth **Normal (Bell-shaped) Curve**!

```
  Original Population (Wildly skewed distribution)
  
       █
       ██
       ███           █
  ─────████──────────███───────► (Not Normal!)
  
                       │
                       │ Take 1,000 random samples of size n >= 30
                       │ and plot each sample mean
                       ▼
                       
  Distribution of Sample Means (Always a smooth Bell Curve!)
  
                       ▲
                      / \
                     /   \
                    /     \
                   /       \
                  /         \
  ───────────────┴───────────┴────────►
                     μ_xbar = μ
```

### Key CLT Formulas

1. **Mean of Sample Means ($\mu_{\bar{x}}$)**: Exactly equals the true population mean ($\mu$).
   $$\mu_{\bar{x}} = \mu$$

2. **Standard Error ($SE$)**: The standard deviation of the sample means:
   $$SE = \frac{\sigma}{\sqrt{n}}$$

> 💡 **Why This Matters**: Because $\sqrt{n}$ is in the denominator, larger sample sizes automatically shrink the Standard Error! Larger samples produce sample means that cluster tightly around the real population mean.

---

## 4. Confidence Intervals: Estimating With Style

A single number estimate (like "average delivery time is 28 minutes") is called a point estimate. But point estimates can be off. A **Confidence Interval (CI)** provides a realistic target range along with a confidence level (e.g. 90%, 95%, or 99%).

```
                       Confidence Interval
                       
                 Lower Bound       Point Estimate       Upper Bound
                      ├──────────────────┼──────────────────┤
                      │◄─ Margin Error ─►│◄─ Margin Error ─►│
```

### Confidence Interval Formula

$$\text{CI} = \bar{x} \pm Z \times \left( \frac{\sigma}{\sqrt{n}} \right)$$

Where:
* $\bar{x}$ = Sample Mean
* $Z$ = Critical Z-score (95% Confidence $\rightarrow Z = 1.96$)
* $\sigma$ or $s$ = Standard Deviation
* $n$ = Sample Size

---

### Real-World Worked Example

**Scenario**: A food delivery app wants to estimate average delivery time in a city. They sample $n = 100$ orders. The sample mean delivery time is $\bar{x} = 28 \text{ minutes}$, with a sample standard deviation of $s = 5 \text{ minutes}$. Calculate a **95% Confidence Interval**.

1. **Identify Values**:
   * $\bar{x} = 28$
   * $s = 5$
   * $n = 100$
   * 95% Confidence Level $\rightarrow Z = 1.96$

2. **Calculate Standard Error ($SE$)**:
   $$SE = \frac{5}{\sqrt{100}} = \frac{5}{10} = 0.5$$

3. **Calculate Margin of Error ($ME$)**:
   $$ME = Z \times SE = 1.96 \times 0.5 = 0.98 \text{ minutes}$$

4. **Calculate Bounds**:
   $$\text{Lower Bound} = 28 - 0.98 = 27.02 \text{ minutes}$$
   $$\text{Upper Bound} = 28 + 0.98 = 28.98 \text{ minutes}$$

5. **Plain English Interpretation**:
   "We are 95% confident that the true average delivery time for all city orders is between 27.02 minutes and 28.98 minutes."

---

## Summary Checklist

- [x] **Sampling Funnel**: Target Population -> Sampling Frame -> Selected Sample -> Responded Sample.
- [x] **Probability Sampling**: Simple Random, Systematic, Stratified, Cluster (allows statistical generalizations).
- [x] **Central Limit Theorem**: Sample means form a bell curve for $n \ge 30$, regardless of original population shape.
- [x] **Standard Error ($SE = \frac{\sigma}{\sqrt{n}}$)** decreases as sample size grows.
- [x] **Confidence Interval**: $\bar{x} \pm Z \times \left(\frac{\sigma}{\sqrt{n}}\right)$ delivers a reliable target range for population estimates.
