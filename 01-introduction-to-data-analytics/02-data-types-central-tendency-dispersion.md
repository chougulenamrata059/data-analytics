# Unit 1.4: Data Types, Central Tendency & Measures of Dispersion

> **Syllabus Reference**: MSBTE Course Code **315326 (Data Analytics - Semester 5, K Scheme)**  
> **Target Learning Outcome (TLO 1.4)**:
> - Calculate and interpret measures of central tendency (Mean, Median, Mode) and measures of dispersion (Range, IQR, Variance, Standard Deviation, CV) for both raw and grouped datasets.

---

## 1. Classification of Data Types

Data analytics relies on properly classifying variables to select appropriate statistical tests, visual charts, and aggregation formulas.

```
                                  DATA TYPES
                                      │
            ┌─────────────────────────┴─────────────────────────┐
            ▼                                                   ▼
 Qualitative / Categorical                           Quantitative / Numerical
(Non-numeric descriptions)                          (Measurable numeric values)
            │                                                   │
     ┌──────┴──────┐                                     ┌──────┴──────┐
     ▼             ▼                                     ▼             ▼
  Nominal       Ordinal                               Discrete     Continuous
 (Labels /     (Ranked /                            (Countable    (Measurable
 Unordered)    Ordered)                             whole numbers) continuous scale)
```

### 1.1 Qualitative (Categorical) Data
Data expressed as non-numeric characteristics, names, or attributes.
- **Nominal Data**: Unordered categories. Values cannot be arranged in a meaningful rank.
  - *Examples*: Blood Group ($A, B, AB, O$), Vehicle Brand (Tesla, Toyota, Ford), Marital Status.
- **Ordinal Data**: Categorical values that possess a clear rank, order, or rating scale.
  - *Examples*: Education Level (*High School, Bachelor's, Master's, PhD*), Customer Satisfaction (*Dissatisfied, Neutral, Satisfied*).

### 1.2 Quantitative (Numerical) Data
Data expressed as measurable numbers where arithmetic operations ($+, -, \times, \div$) carry true mathematical meaning.
- **Discrete Data**: Finite or countable whole numbers resulting from counting.
  - *Examples*: Number of defective components in a batch ($0, 1, 2, \dots$), daily website visitors, hospital bed count.
- **Continuous Data**: Infinite possible numeric values within a given interval, resulting from precision measurement.
  - *Examples*: Server response latency ($45.32\text{ ms}$), ambient temperature ($24.85^\circ\text{C}$), patient weight ($68.45\text{ kg}$).

### 1.3 Structural Classification
- **Structured Data**: Rigid tabular data organized into rows and columns (e.g. SQL databases, CSV files, Excel spreadsheets).
- **Semi-Structured Data**: Flexible data containing tags, markers, or key-value pairs (e.g. JSON, XML, YAML files).
- **Unstructured Data**: Raw, unorganized digital artifacts lacking a predefined schema (e.g. video files, audio logs, raw text PDFs, satellite imagery).

---

## 2. Measures of Central Tendency (Summary Averages)

Measures of central tendency identify a single central numeric value that represents the center or typical value of an entire distribution.

---

### 2.1 The Arithmetic Mean

The **Arithmetic Mean** is the sum of all observation values divided by the total number of observations.

#### Formally Defined Equations

* **Population Mean ($\mu$)**:
  $$\mu = \frac{\sum_{i=1}^{N} X_i}{N}$$

* **Sample Mean ($\bar{x}$)**:
  $$\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n}$$

* **Grouped Frequency Distribution Mean**:
  $$\bar{x} = \frac{\sum_{i=1}^{k} f_i m_i}{\sum_{i=1}^{k} f_i}$$
  *Where $f_i$ is class frequency and $m_i$ is class midpoint ($m_i = \frac{\text{Lower Limit} + \text{Upper Limit}}{2}$).*

---

#### Specialized Variations of the Mean
1. **Weighted Mean**: Used when observations carry unequal relative importance or weights ($w_i$).
   $$\bar{x}_w = \frac{\sum w_i x_i}{\sum w_i}$$
2. **Trimmed Mean**: Calculated after removing a specified percentage (e.g. 5% or 10%) of the smallest and largest extreme values to diminish outlier impact.
3. **Geometric Mean**: Used for compounding growth rates, financial returns, and ratios.
   $$\text{GM} = \left(\prod_{i=1}^{n} x_i\right)^{\frac{1}{n}} = \sqrt[n]{x_1 \times x_2 \times \dots \times x_n}$$

---

### 2.2 The Median

The **Median** ($M_d$) is the exact middle observation value when raw data is sorted in ascending order. It partitions the dataset into two equal halves (50% below, 50% above).

#### Calculation Steps for Raw (Ungrouped) Data
1. Arrange raw dataset of $n$ observations in ascending order.
2. **If $n$ is Odd**: 
   $$M_d = \text{Value at position } \left(\frac{n + 1}{2}\right)$$
3. **If $n$ is Even**: 
   $$M_d = \frac{\text{Value at position } \left(\frac{n}{2}\right) + \text{Value at position } \left(\frac{n}{2} + 1\right)}{2}$$

---

#### Calculation Formula for Continuous Grouped Data
$$M_d = L + \left( \frac{\frac{N}{2} - CF}{f} \right) \times h$$

Where:
- $L$ = Lower class boundary of the median class.
- $N = \sum f_i$ = Total frequency.
- $CF$ = Cumulative frequency of the class immediately preceding the median class.
- $f$ = Frequency of the median class.
- $h$ = Class width / interval size ($h = \text{Upper Limit} - \text{Lower Limit}$).

---

### 2.3 The Mode

The **Mode** ($M_o$) is the observation value that occurs with the highest frequency in a dataset.

- **Unimodal**: One dominant mode (e.g. $[4, 6, 6, 6, 9] \rightarrow M_o = 6$).
- **Bimodal**: Two modes tied for highest frequency (e.g. $[2, 2, 5, 8, 8] \rightarrow M_o = 2 \text{ and } 8$).
- **Multimodal**: Three or more modes.
- **No Mode**: All values occur with equal frequency.

---

#### Calculation Formula for Continuous Grouped Data
$$M_o = L + \left( \frac{f_1 - f_0}{2f_1 - f_0 - f_2} \right) \times h$$

Where:
- $L$ = Lower boundary of the modal class (class with maximum frequency).
- $f_1$ = Frequency of the modal class.
- $f_0$ = Frequency of the class preceding the modal class.
- $f_2$ = Frequency of the class succeeding the modal class.
- $h$ = Width of the modal class interval.

---

### 2.4 Empirical Relationship Between Mean, Median, and Mode

For moderately skewed unimodal frequency distributions, Pearson's empirical formula connects all three measures:

$$\text{Mode} \approx 3(\text{Median}) - 2(\text{Mean})$$

```
  Positively Skewed (Right-Skewed)        Symmetrical (Normal)         Negatively Skewed (Left-Skewed)
  
          Mode                                   Mean                           Mode
         /|\                                    /|\                            /|\
        / | \                                  / | \                          / | \
       /  |  \                                /  |  \                        /  |  \
      /   |   \ Median                       /   |   \                      /   |   \ Median
     /    |    \                            /    |    \                    /    |    \
    /     |     \ Mean                     /  Median   \             Mean /     |     \
  └───────┴───────┴──────►               └───────┴───────┴──────►     └───────┴───────┴──────►
  Mode < Median < Mean                    Mode = Median = Mean         Mean < Median < Mode
```

---

## 3. Step-by-Step Worked Numerical Problem: Grouped Data

### Problem Statement
The following table shows the distribution of daily processing times (in seconds) for 50 API microservice calls:

| Class Interval (Seconds) | Frequency ($f_i$) |
| :---: | :---: |
| 10 - 20 | 6 |
| 20 - 30 | 12 |
| 30 - 40 | 18 |
| 40 - 50 | 10 |
| 50 - 60 | 4 |

**Task**: Calculate the Mean, Median, and Mode for this grouped dataset.

---

### Step 1: Construct the Frequency Calculation Table

| Class Interval | Frequency ($f_i$) | Midpoint ($m_i$) | $f_i \times m_i$ | Cumulative Frequency ($CF$) |
| :---: | :---: | :---: | :---: | :---: |
| 10 - 20 | 6 | 15 | 90 | 6 |
| 20 - 30 | 12 | 25 | 300 | 18 |
| **30 - 40** *(Modal/Median Class)* | **18** | **35** | **630** | **36** |
| 40 - 50 | 10 | 45 | 450 | 46 |
| 50 - 60 | 4 | 55 | 220 | 50 |
| **Total** | **$N = 50$** | - | **$\sum f_i m_i = 1690$** | - |

---

### Step 2: Calculate the Mean ($\bar{x}$)
$$\bar{x} = \frac{\sum f_i m_i}{N} = \frac{1690}{50} = \mathbf{33.80\text{ seconds}}$$

---

### Step 3: Calculate the Median ($M_d$)
1. Identify Median Class Position: $\frac{N}{2} = \frac{50}{2} = 25$.
2. Looking at $CF$, $25$ falls within the **30 - 40** class interval ($CF = 36$).
3. Identify Variables: $L = 30$, $CF = 18$, $f = 18$, $h = 10$.
4. Compute:
   $$M_d = 30 + \left(\frac{25 - 18}{18}\right) \times 10 = 30 + \left(\frac{7}{18}\right) \times 10 = 30 + 3.89 = \mathbf{33.89\text{ seconds}}$$

---

### Step 4: Calculate the Mode ($M_o$)
1. Identify Modal Class: Maximum frequency $f_1 = 18$ occurs in class **30 - 40**.
2. Identify Variables: $L = 30$, $f_1 = 18$, $f_0 = 12$, $f_2 = 10$, $h = 10$.
3. Compute:
   $$M_o = 30 + \left( \frac{18 - 12}{2(18) - 12 - 10} \right) \times 10 = 30 + \left( \frac{6}{36 - 22} \right) \times 10 = 30 + \left(\frac{6}{14}\right) \times 10 = 30 + 4.29 = \mathbf{34.29\text{ seconds}}$$

---

## 4. Measures of Dispersion (Spread Metrics)

While central tendency locates the middle, **Measures of Dispersion** measure the extent to which individual observations vary or spread out around that center.

---

### 4.1 Range & Coefficient of Range

#### 1. Absolute Range
The difference between the maximum and minimum observation values in a dataset.

$$\text{Range} = X_{\text{max}} - X_{\text{min}}$$

#### 2. Coefficient of Range (Relative Range)
$$\text{Coefficient of Range} = \frac{X_{\text{max}} - X_{\text{min}}}{X_{\text{max}} + X_{\text{min}}}$$

---

### 4.2 Interquartile Range (IQR) & Quartile Deviation

Quartiles partition an ascending dataset into 4 equal quarters (25% each):
- **$Q_1$ (First Quartile / 25th Percentile)**: Cuts off bottom 25% of data.
- **$Q_2$ (Second Quartile / 50th Percentile)**: The Median.
- **$Q_3$ (Third Quartile / 75th Percentile)**: Cuts off top 25% of data.

```
  Boxplot & Quartile Structure:
  
  Xmin          Q1 (25%)       Q2 (50% / Median)   Q3 (75%)       Xmax
   ├─────────────┼─────────────────────┼─────────────┼──────────────┤
                 │◄───────────── IQR ───────────────►│
```

#### Formulations
- **Interquartile Range (IQR)**:
  $$\text{IQR} = Q_3 - Q_1$$

- **Quartile Deviation (Semi-IQR)**:
  $$\text{QD} = \frac{Q_3 - Q_1}{2}$$

#### Outlier Detection Fences ($1.5 \times \text{IQR}$ Rule)
An observation point $x$ is flagged as an **Outlier** if:
$$x < Q_1 - (1.5 \times \text{IQR}) \quad \text{or} \quad x > Q_3 + (1.5 \times \text{IQR})$$

---

### 4.3 Variance & Standard Deviation

Variance measures the arithmetic mean of squared deviations from the mean.

#### Formally Defined Equations

| Type | Variance | Standard Deviation |
| :--- | :--- | :--- |
| **Population** | $\sigma^2 = \frac{\sum_{i=1}^{N} (X_i - \mu)^2}{N}$ | $\sigma = \sqrt{\frac{\sum_{i=1}^{N} (X_i - \mu)^2}{N}}$ |
| **Sample** *(Unbiased)* | $s^2 = \frac{\sum_{i=1}^{n} (x_i - \bar{x})^2}{n - 1}$ | $s = \sqrt{\frac{\sum_{i=1}^{n} (x_i - \bar{x})^2}{n - 1}}$ |

> 📌 **Bessel's Correction ($n-1$)**: Dividing sample variance by $n-1$ instead of $n$ corrects sampling bias because a sample mean $\bar{x}$ tends to be slightly closer to sample data points than the true population mean $\mu$.

---

### 4.4 Coefficient of Variation (CV)

The **Coefficient of Variation** expresses the standard deviation as a percentage of the mean. It is unitless, enabling direct relative consistency comparison between two separate datasets with different measurement units.

$$\text{CV} = \left( \frac{s}{\bar{x}} \right) \times 100\%$$

- **Lower CV ($\%$):** Indicates higher consistency, lower relative risk, and lower relative variability.
- **Higher CV ($\%$):** Indicates higher volatility and greater relative dispersion.

---

### 4.5 The Empirical Rule (68 - 95 - 99.7 Rule)

For a bell-shaped Normal distribution $N(\mu, \sigma^2)$:

```
                                μ (Mean)
                                  │
                        ┌─────────┴─────────┐
               ┌────────┴────────┐┌─────────┴────────┐
           -1σ │     34.13%      ││     34.13%      │ +1σ
               └─────────────────┘└──────────────────┘
              ◄────────────── 68.26% ──────────────►
           -2σ ◄───────────────── 95.44% ─────────────────► +2σ
        -3σ ◄──────────────────── 99.74% ────────────────────► +3σ
```

- **$\mu \pm 1\sigma$**: Contains approximately **68.26%** of all observations.
- **$\mu \pm 2\sigma$**: Contains approximately **95.44%** of all observations.
- **$\mu \pm 3\sigma$**: Contains approximately **99.74%** of all observations.

---

## 5. Step-by-Step Worked Numerical Problem: Sample Spread Metrics

### Problem Statement
A quality assurance test measures the battery life (in hours) of 6 randomly sampled laptops:  
$$\text{Data } x = [10, 12, 14, 15, 17, 18]$$

**Task**: Calculate the Sample Mean ($\bar{x}$), Sample Variance ($s^2$), Sample Standard Deviation ($s$), and Coefficient of Variation ($\text{CV}$).

---

### Step 1: Calculate Sample Mean ($\bar{x}$)
$$n = 6$$
$$\bar{x} = \frac{10 + 12 + 14 + 15 + 17 + 18}{6} = \frac{86}{6} = \mathbf{14.33\text{ hours}}$$

---

### Step 2: Construct the Deviations Table

| $i$ | $x_i$ | Deviation $(x_i - \bar{x})$ | Squared Deviation $(x_i - \bar{x})^2$ |
| :---: | :---: | :---: | :---: |
| 1 | 10 | $10 - 14.33 = -4.33$ | 18.75 |
| 2 | 12 | $12 - 14.33 = -2.33$ | 5.43 |
| 3 | 14 | $14 - 14.33 = -0.33$ | 0.11 |
| 4 | 15 | $15 - 14.33 = +0.67$ | 0.45 |
| 5 | 17 | $17 - 14.33 = +2.67$ | 7.13 |
| 6 | 18 | $18 - 14.33 = +3.67$ | 13.47 |
| **Sum** | **$\sum x_i = 86$** | **$\sum (x_i - \bar{x}) = 0.00$** | **$\sum (x_i - \bar{x})^2 = 45.34$** |

---

### Step 3: Compute Sample Variance ($s^2$)
$$s^2 = \frac{\sum (x_i - \bar{x})^2}{n - 1} = \frac{45.34}{6 - 1} = \frac{45.34}{5} = \mathbf{9.07\text{ hours}^2}$$

---

### Step 4: Compute Sample Standard Deviation ($s$)
$$s = \sqrt{s^2} = \sqrt{9.07} = \mathbf{3.01\text{ hours}}$$

---

### Step 5: Compute Coefficient of Variation ($\text{CV}$)
$$\text{CV} = \left(\frac{s}{\bar{x}}\right) \times 100\% = \left(\frac{3.01}{14.33}\right) \times 100\% = \mathbf{21.00\%}$$

---

## 6. Python Code Implementation

This Python script performs descriptive statistical analysis using NumPy, SciPy, and Pandas.

```python
import numpy as np
import pandas as pd
from scipy import stats

# Sample raw data array
data = np.array([10, 12, 14, 15, 17, 18, 45]) # Note 45 is an extreme outlier

# 1. Central Tendency
mean_val = np.mean(data)
median_val = np.median(data)
mode_val = stats.mode(data, keepdims=True).mode[0]

print("--- CENTRAL TENDENCY ---")
print(f"Mean:   {mean_val:.2f}")
print(f"Median: {median_val:.2f}")
print(f"Mode:   {mode_val:.2f}")

# 2. Measures of Dispersion
range_val = np.ptp(data) # Peak-to-peak (Max - Min)
q1, q3 = np.percentile(data, [25, 75])
iqr_val = q3 - q1
sample_var = np.var(data, ddof=1) # ddof=1 applies Bessel's correction (n-1)
sample_std = np.std(data, ddof=1)
cv_val = (sample_std / mean_val) * 100

print("\n--- MEASURES OF DISPERSION ---")
print(f"Range:              {range_val:.2f}")
print(f"IQR (Q3 - Q1):      {iqr_val:.2f}")
print(f"Sample Variance:    {sample_var:.2f}")
print(f"Sample Std Dev:     {sample_std:.2f}")
print(f"Coeff of Variation: {cv_val:.2f}%")

# 3. Outlier Fences
lower_fence = q1 - (1.5 * iqr_val)
upper_fence = q3 + (1.5 * iqr_val)
outliers = data[(data < lower_fence) | (data > upper_fence)]
print(f"\nOutliers Detected:  {outliers}")
```

---

## 7. MSBTE Exam Practice Questions & Model Answers

### Question 1 (6 Marks): Calculate Mean, Median, and Standard Deviation for raw sample: $[5, 8, 11, 12, 14]$.
**Model Answer**:
1. **Sample Count**: $n = 5$.
2. **Mean**: $\bar{x} = \frac{5 + 8 + 11 + 12 + 14}{5} = \frac{50}{5} = \mathbf{10.0}$.
3. **Median**: Ascending data is already sorted. $n=5$ (odd).  
   Position $\frac{5+1}{2} = 3^{\text{rd}}$ item $\rightarrow \mathbf{11.0}$.
4. **Deviations Squared**:
   - $(5 - 10)^2 = 25$
   - $(8 - 10)^2 = 4$
   - $(11 - 10)^2 = 1$
   - $(12 - 10)^2 = 4$
   - $(14 - 10)^2 = 16$  
   - Sum $\sum (x_i - \bar{x})^2 = 25 + 4 + 1 + 4 + 16 = \mathbf{50}$.
5. **Sample Variance**: $s^2 = \frac{50}{5 - 1} = \frac{50}{4} = \mathbf{12.5}$.
6. **Standard Deviation**: $s = \sqrt{12.5} = \mathbf{3.54}$.

### Question 2 (4 Marks): Why is Median preferred over Mean for skewed income data?
**Model Answer**:
The Mean sums all values and divides by count, making it extremely sensitive to extreme high outliers (e.g. billionaire salaries). Extreme values pull the mean far to the right, presenting an unnaturally high average income. The Median represents the middle 50th percentile rank and is robust against extreme values, accurately reflecting typical household earnings.

---

## Summary Checklist

- [x] Classified variables into Qualitative (Nominal, Ordinal) and Quantitative (Discrete, Continuous).
- [x] Calculated Mean, Median, and Mode for raw and grouped frequency distributions.
- [x] Internalized empirical formula: $\text{Mode} \approx 3(\text{Median}) - 2(\text{Mean})$.
- [x] Mastered IQR, Outlier fences ($1.5 \times \text{IQR}$), Variance ($s^2$), and Standard Deviation ($s$).
- [x] Computed Coefficient of Variation ($\text{CV}$) for comparing relative consistency.
