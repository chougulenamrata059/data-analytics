# Unit 1.4: Data Types, Central Tendency & Dispersion

When looking at a fresh dataset, your first job is to figure out two things: where the middle sits (Central Tendency) and how crazy the numbers spread out around that middle (Dispersion).

This module breaks down data types, the big three averages (Mean, Median, Mode), and spread metrics (Range, IQR, Variance, Standard Deviation).

---

## 1. Data Types: Discrete vs. Continuous

Numeric data comes in two distinct flavors: counts and measurements.

```
                      ┌─────────────────────────┐
                      │     Types of Data       │
                      └────────────┬────────────┘
                                   │
          ┌────────────────────────┴────────────────────────┐
          ▼                                                 ▼
┌───────────────────┐                             ┌───────────────────┐
│    Qualitative    │                             │    Quantitative   │
│   (Categorical)   │                             │    (Numerical)    │
└─────────┬─────────┘                             └─────────┬─────────┘
          │                                                 │
   ┌──────┴──────┐                                   ┌──────┴──────┐
   ▼             ▼                                   ▼             ▼
Nominal       Ordinal                             Discrete     Continuous
(Car Brand,   (T-shirt                            (Counts,     (Exact Time,
Eye Color)    Size)                               Items)       Weight)
```

### Discrete vs. Continuous Breakdown

1. **Discrete Data (Whole Counts)**: Values you count in whole steps. You cannot split discrete numbers into fractional pieces without losing real-world sense.
   * **Playful Examples**: Unread WhatsApp messages (342 messages, not 342.7 messages), concert tickets bought, number of slices of pizza eaten.
2. **Continuous Data (Measurements)**: Values measured along a continuous scale. Continuous numbers can take any decimal precision imaginable.
   * **Playful Examples**: Exact workout duration (45.32 minutes), coffee temperature ($68.4^\circ\text{C}$), precise runner sprint speed.

---

## 2. Measures of Central Tendency (Finding the Middle)

Central tendency summarizes an entire dataset using one representative central number.

### 1. The Mean (Arithmetic Average)

Add up all values and divide by the total number of items.

#### Formulas

* **Population Mean ($\mu$)**:
  $$\mu = \frac{\sum_{i=1}^{N} X_i}{N}$$

* **Sample Mean ($\bar{x}$)**:
  $$\bar{x} = \frac{\sum_{i=1}^{n} x_i}{n}$$

#### Playful Example
Suppose five roommates track their weekend movie ticket spending in dollars: $[12, 14, 15, 13, 16]$.
$$\text{Mean Spending} = \frac{12 + 14 + 15 + 13 + 16}{5} = \frac{70}{5} = \$14$$

#### The Outlier Trap
The mean is a great summary until extreme values (outliers) crash the party. 

Suppose 4 regular friends hanging out at a local diner have a net worth of $\$20,000$ each. Then a tech billionaire walks into the diner with a net worth of $\$200,000,000$.

* **Average Net Worth**: $\frac{20000 + 20000 + 20000 + 20000 + 200000000}{5} = \$40,016,000$
* Suddenly, the average makes everyone look like a multi-millionaire on paper, even though 4 out of 5 people have $\$20,000$.

---

### 2. The Median (The Middle Value)

The median is the exact middle value when your data is lined up from smallest to largest. It cuts the dataset in half (50% below, 50% above).

#### How to Calculate

1. Sort data from smallest to largest.
2. If total count $n$ is **odd**, pick the exact middle item at position $\frac{n+1}{2}$.
3. If total count $n$ is **even**, average the two middle items at positions $\frac{n}{2}$ and $\frac{n}{2} + 1$.

#### Playful Example (Resisting Outliers)
Let's check apartment rents in a neighborhood: $[\$1,200, \$1,250, \$1,300, \$1,350, \$12,000]$ (where $\$12,000$ is a luxury penthouse).

* **Sorted Rents**: $[\$1,200, \$1,250, \mathbf{\$1,300}, \$1,350, \$12,000]$
* **Mean Rent**: $\$3,220$ (Distorted by penthouse!)
* **Median Rent**: $\$1,300$ (Represents typical rent accurately!)

> 💡 **Rule of Thumb**: When data has wild outliers (like salaries, house prices, or web browsing time), always trust the **Median** over the Mean.

---

### 3. The Mode (Most Popular Value)

The mode is simply the value that pops up most frequently.

* **Unimodal**: One single top score (e.g. $[3, 5, 5, 5, 8] \rightarrow \text{Mode} = 5$).
* **Bimodal**: Two values tied for top spot (e.g. $[2, 2, 7, 9, 9] \rightarrow \text{Modes} = 2 \text{ and } 9$).
* **No Mode**: Every number appears only once (e.g. $[10, 20, 30, 40]$).

#### Why Mode is Unique
Mode is the only measure of central tendency that works on **Nominal** categorical data. You cannot calculate the mean or median of shoe colors, but you can definitely find the Mode ("Black").

---

### Skewness & Central Tendency Placement

The way your Mean, Median, and Mode line up tells you the shape of your data:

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

## 3. Measures of Dispersion (How Wild is the Spread?)

Central tendency gives you the middle point, but dispersion reveals how scattered the data points are around that middle.

Two coffee shops might serve coffee at an average temperature of $65^\circ\text{C}$:
* **Shop A**: $[64^\circ\text{C}, 65^\circ\text{C}, 65^\circ\text{C}, 66^\circ\text{C}] \rightarrow \text{Super consistent!}$
* **Shop B**: $[40^\circ\text{C}, 50^\circ\text{C}, 80^\circ\text{C}, 90^\circ\text{C}] \rightarrow \text{One cup is ice water, the next burns your tongue!}$

---

### 1. Range

The total span from highest to lowest number.

$$\text{Range} = \text{Maximum} - \text{Minimum}$$

* **Example**: If weekend gym visit times range from 20 minutes (shortest) to 120 minutes (longest), Range = $120 - 20 = 100 \text{ minutes}$.

---

### 2. Interquartile Range (IQR)

The IQR measures the spread of the middle 50% of your data, ignoring the extreme 25% on both ends.

* **$Q_1$ (25th Percentile)**: Median of lower half.
* **$Q_2$ (50th Percentile)**: Overall Median.
* **$Q_3$ (75th Percentile)**: Median of upper half.

$$\text{IQR} = Q_3 - Q_1$$

```
  Boxplot Visualization:
  
  Min           Q1          Q2 (Median)        Q3          Max
   ├─────────────┼───────────────┼──────────────┼───────────┤
                 │◄─────────── IQR ────────────►│
                 │      Middle 50% of Data     │
```

#### Spotting Outliers ($1.5 \times \text{IQR}$ Rule)
A number $X$ is officially flagged as an **Outlier** if it strays beyond these fences:
* **Lower Fence**: $Q_1 - (1.5 \times \text{IQR})$
* **Upper Fence**: $Q_3 + (1.5 \times \text{IQR})$

---

### 3. Variance

Variance calculates the average squared distance of each data point from the mean.

#### Formulas

* **Population Variance ($\sigma^2$)**:
  $$\sigma^2 = \frac{\sum (X_i - \mu)^2}{N}$$

* **Sample Variance ($s^2$)**:
  $$s^2 = \frac{\sum (x_i - \bar{x})^2}{n - 1}$$

> 🧠 **Why $n - 1$?**: Dividing sample variance by $n - 1$ (Bessel's Correction) compensates for small sample randomness, giving an unbiased estimate of population variance.

---

### 4. Standard Deviation (The Gold Standard of Spread)

Standard deviation ($\sigma$ or $s$) is the square root of variance. It puts spread back into original measurement units (dollars, minutes, kilograms), making it intuitive.

$$s = \sqrt{s^2}$$

#### The Empirical Rule (68 - 95 - 99.7 Rule)
For Bell-shaped (Normal) data distributions:

```
                              μ (Mean)
                                │
                      ┌─────────┴─────────┐
             ┌────────┴────────┐┌─────────┴────────┐
         -1σ │     34.1%       ││      34.1%       │ +1σ
             └─────────────────┘└──────────────────┘
            ◄────────────── 68.2% ──────────────►
         -2σ ◄───────────────── 95.4% ─────────────────► +2σ
      -3σ ◄──────────────────── 99.7% ────────────────────► +3σ
```

* **68.2%** of data falls within $\pm 1$ Standard Deviation ($\mu \pm 1\sigma$).
* **95.4%** of data falls within $\pm 2$ Standard Deviations ($\mu \pm 2\sigma$).
* **99.7%** of data falls within $\pm 3$ Standard Deviations ($\mu \pm 3\sigma$).

---

## Quick Reference Summary

| Measure | Metric Type | Best Used When... | Outlier Sensitive? |
| :--- | :--- | :--- | :--- |
| **Mean** | Central Tendency | Data is symmetric with no wild spikes | **Yes** |
| **Median** | Central Tendency | Data is skewed or has big outliers | **No** (Robust) |
| **Mode** | Central Tendency | Working with categorical/nominal labels | **No** |
| **Range** | Dispersion | Needing a quick snapshot of full spread | **Yes** |
| **IQR** | Dispersion | Analyzing middle 50% and catching outliers | **No** (Robust) |
| **Std Dev** | Dispersion | Measuring standard spread in normal data | **Yes** |
