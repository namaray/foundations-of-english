---
title: Measures of Central Tendency
description: Arithmetic, geometric, harmonic and weighted means, median, quartiles, deciles and percentiles, and mode, for ungrouped, discrete and grouped data, with graphical methods and the location of averages on skewed and symmetric curves.
sidebar:
  label: "3. Measures of central tendency"
  order: 3
---

:::tip[In short]
A **measure of central tendency** (an **average**) is a single value near the centre that represents a whole data set. It shows where the distribution sits on the X-axis, so it is also called a **measure of location**. The main types are the **arithmetic mean** (sum ÷ count), **geometric mean** (for growth rates), **harmonic mean** (for rates such as speed), **weighted mean** (when values matter unequally), the **median** and other **partition values** (**quartiles, deciles, percentiles**), and the **mode** (most frequent value). For any data set, **A.M. ≥ G.M. ≥ H.M.** The mean, median and mode are equal in a **symmetric** distribution and separate in a **skewed** one. *(Lecture slides: Measures of Central Tendency)*
:::

## What a measure of central tendency is

When we compare two or more data sets, frequency tables and graphs aren't enough: we need to **condense** each data set into **one value**. That value usually lies somewhere in the **centre** and represents the entire data set, so it is called a **measure of central tendency** or an **average**. Because an average shows the **location** of the distribution on the X-axis, it is also called a **measure of location** or **position**.

The slides cover five types: (1) the **arithmetic mean (A.M.)**, (2) the **geometric mean (G.M.)**, (3) the **harmonic mean (H.M.)**, (4) the **median**, with **quartiles, deciles and percentiles**, and (5) the **mode**. Each can be found for **ungrouped** data (a plain list), **discrete grouped** data (values with frequencies) and **grouped** data (class intervals). The same three example data sets are used throughout:

- **Ungrouped:** 5, 3, 9, 2, 7, 5, 8 ($N = 7$)
- **Discrete grouped:** $x_i$ = 2, 4, 6, 8, 10, 12, 14 with $f_i$ = 4, 6, 10, 12, 8, 7, 3 ($N = 50$)
- **Grouped:** marks 10–14, 15–19, 20–24, 25–29, 30–34, 35–39 with $f_i$ = 3, 4, 6, 5, 7, 5 ($N = 30$)

## Arithmetic mean (A.M.)

The **arithmetic mean** is the sum of all the values divided by how many there are. It is the most widely used average because it is **simple** and **uses every value equally**, which makes it useful in economics, finance and almost every field.

**Ungrouped data:** $\bar{x} = \dfrac{\text{Sum of all observations}}{\text{Total number of observations}} = \dfrac{\sum x_i}{N}$

For 5, 3, 9, 2, 7, 5, 8: $\bar{x} = \dfrac{39}{7} = 5.57$.

**Discrete and grouped data:** $\bar{x} = \dfrac{\sum f_i x_i}{\sum f_i}$, where for grouped data $x_i$ is the **class mark** (midpoint).

| Discrete data | | | Grouped data | | | |
|---|---|---|---|---|---|---|
| $x_i$ | $f_i$ | $f_ix_i$ | Marks | Class mark $x_i$ | $f_i$ | $f_ix_i$ |
| 2 | 4 | 8 | 10–14 | 12 | 3 | 36 |
| 4 | 6 | 24 | 15–19 | 17 | 4 | 68 |
| 6 | 10 | 60 | 20–24 | 22 | 6 | 132 |
| 8 | 12 | 96 | 25–29 | 27 | 5 | 135 |
| 10 | 8 | 80 | 30–34 | 32 | 7 | 224 |
| 12 | 7 | 84 | 35–39 | 37 | 5 | 185 |
| 14 | 3 | 42 | | | | |
| **Total** | **50** | **394** | **Total** | | **30** | **780** |

Discrete: $\bar{x} = \dfrac{394}{50} = 7.88$. Grouped: $\bar{x} = \dfrac{780}{30} = 26$.

## Geometric mean (G.M.)

The **geometric mean** is used when values combine by **multiplication**, as with **population growth rates**, **investment returns over time**, or anything with **compounding**. It gives a more accurate average rate of change than the arithmetic mean, because it averages the **logarithms** of the values. It is defined as the **$N$-th root of the product** of $N$ positive values:

$\text{G.M.} = \sqrt[N]{x_1 \times x_2 \times \cdots \times x_N}$

In practice we use logarithms (base 10):

| Ungrouped | Discrete and grouped |
|---|---|
| $\text{G.M.} = 10^{\frac{\sum \log x_i}{N}}$ | $\text{G.M.} = 10^{\frac{\sum f_i \log x_i}{\sum f_i}}$ |

**Ungrouped example (5, 3, 9, 2, 7, 5, 8):** the logs are 0.699, 0.477, 0.954, 0.301, 0.845, 0.699, 0.903, so $\sum \log x_i = 4.878$ and $\text{G.M.} = 10^{4.878/7} = 10^{0.6969} = 4.98$.

**Discrete example:** $\sum f_i \log x_i = 42.428$, so $\text{G.M.} = 10^{42.428/50} = 10^{0.8486} = 7.056$.

**Grouped example** (using class marks 12, 17, 22, 27, 32, 37): $\sum f_i \log x_i = 41.74775$, so $\text{G.M.} = 10^{41.74775/30} = 10^{1.3916} = 24.637$.

## Harmonic mean (H.M.)

The **harmonic mean** is used when **smaller values should count more heavily**, especially for **rates and ratios** such as **speeds**. It is less affected by large outliers than the arithmetic mean. It is the **reciprocal of the arithmetic mean of the reciprocals** of the values:

| Ungrouped | Discrete and grouped |
|---|---|
| $\text{H.M.} = \dfrac{N}{\sum \frac{1}{x_i}}$ | $\text{H.M.} = \dfrac{\sum f_i}{\sum \frac{f_i}{x_i}}$ |

**Ungrouped example:** $\sum \frac{1}{x_i} = 0.2 + 0.3333 + 0.1111 + 0.5 + 0.1429 + 0.2 + 0.125 = 1.6123$, so $\text{H.M.} = \dfrac{7}{1.6123} = 4.3416$.

**Discrete example:** $\sum \frac{f_i}{x_i} = 8.2643$, so $\text{H.M.} = \dfrac{50}{8.2643} = 6.0501$.

**Grouped example:** $\sum \frac{f_i}{x_i} = 1.2971$, so $\text{H.M.} = \dfrac{30}{1.2971} = 23.1287$.

### Relations between A.M., G.M. and H.M.

For any data set of positive values, **A.M. ≥ G.M. ≥ H.M.** The examples confirm this: ungrouped 5.57 ≥ 4.98 ≥ 4.34; discrete 7.88 ≥ 7.056 ≥ 6.05; grouped 26 ≥ 24.64 ≥ 23.13. The three are equal only when all the values are the same.

The slides also note that $\text{G.M.}^2 = \text{A.M.} \times \text{H.M.}$ This is **exactly true for two positive numbers** (for 4 and 9: A.M. = 6.5, G.M. = 6, H.M. = 72/13 ≈ 5.54, and $6.5 \times 5.54 = 36 = 6^2$). For more than two values it holds only approximately.

## Weighted arithmetic mean

A **weighted mean** is used when **not all values are equally important**. Each value $x_i$ gets a **weight** $w_i$ showing its importance, so the average reflects that importance:

$\bar{x}_w = \dfrac{x_1w_1 + x_2w_2 + \cdots + x_nw_n}{w_1 + w_2 + \cdots + w_n} = \dfrac{\sum x_i w_i}{\sum w_i}$

**Example 1 (average cost per item):**

| Item | Number of items ($w_i$) | Cost per item ($x_i$) | $x_iw_i$ |
|---|---|---|---|
| Powder | 2 | \$45 | \$90 |
| Soap | 4 | \$12 | \$48 |
| Pen | 5 | \$15 | \$75 |
| Instrument box | 4 | \$25.50 | \$102 |
| **Total** | **15** | | **\$315** |

$\bar{x}_w = \dfrac{315}{15} = 21$, so the weighted mean is **\$21 per item**.

**Example 2 (combined mean):** three groups have average earnings of \$150, \$170 and \$140. The first two groups have 17 and 12 people, and the combined average is \$153.25. How many people are in the third group? Using $\bar{x}_w = \dfrac{n_1\bar{x}_1 + n_2\bar{x}_2 + n\bar{x}_3}{n_1 + n_2 + n}$:

$153.25 = \dfrac{17(150) + 12(170) + 140n}{29 + n} \Rightarrow 4444.25 + 153.25n = 4590 + 140n \Rightarrow 13.25n = 145.75 \Rightarrow n = 11$

### Properties of summation

These rules make calculations with $\sum$ easier ($k$, $a$, $b$ are constants):

1. $\sum_{i=1}^{N} k = Nk$
2. $\sum_{i=1}^{N} k x_i = k \sum_{i=1}^{N} x_i$
3. $\sum_{i=1}^{N} (a + b x_i) = Na + b \sum_{i=1}^{N} x_i$
4. $\sum_{i=1}^{N} (a x_i + b y_i) = a \sum_{i=1}^{N} x_i + b \sum_{i=1}^{N} y_i$

## Median

The **median** is the value that **divides an ordered distribution into two equal parts**: half the observations lie below it and half above. The data must first be arranged in **ascending (or descending) order**.

**Ungrouped data:**

$M_e = \begin{cases} \left(\dfrac{N+1}{2}\right)^{\text{th}} \text{ value}, & N \text{ odd} \\[2ex] \dfrac{1}{2}\left[\left(\dfrac{N}{2}\right)^{\text{th}} \text{ value} + \left(\dfrac{N}{2}+1\right)^{\text{th}} \text{ value}\right], & N \text{ even} \end{cases}$

*Example (odd):* 5, 3, 9, 2, 7, 5, 8 → ordered 2, 3, 5, **5**, 7, 8, 9. With $N = 7$, the median is the $\frac{7+1}{2} = 4$th value $= 5$.

*Example (even):* 5, 3, 9, 7, 5, 8 → ordered 3, 5, **5, 7**, 8, 9. With $N = 6$, the median $= \frac{1}{2}(3\text{rd} + 4\text{th}) = \frac{5 + 7}{2} = 6$.

**Discrete grouped data:** make the cumulative frequency column and use the same position rule. For the discrete example ($N = 50$, even), the median $= \frac{1}{2}(25\text{th} + 26\text{th value})$. The C.F. column (4, 10, 20, 32, …) shows that values 21 to 32 are all 8, so the median $= \frac{8 + 8}{2} = 8$.

**Grouped data:** first find the **median class**, the class containing the $\left(\frac{N}{2}\right)$th value, using the C.F. column. Then:

$M_e = l + \dfrac{h}{f}\left(\dfrac{N}{2} - C\right)$

where $l$ = lower class boundary of the median class, $h$ = class size, $f$ = frequency of the median class, and $C$ = cumulative frequency of the class **before** the median class.

| Marks | Class boundary | $f_i$ | C.F. |
|---|---|---|---|
| 10–14 | 9.5–14.5 | 3 | 3 |
| 15–19 | 14.5–19.5 | 4 | 7 |
| 20–24 | 19.5–24.5 | 6 | 13 |
| **25–29** | **24.5–29.5** | **5** | **18** |
| 30–34 | 29.5–34.5 | 7 | 25 |
| 35–39 | 34.5–39.5 | 5 | 30 |

$\frac{N}{2} = 15$, which falls in the 4th class (C.F. 18), so $l = 24.5$, $h = 5$, $f = 5$, $C = 13$:

$M_e = 24.5 + \dfrac{5}{5}(15 - 13) = 26.5$

## Quartiles, deciles and percentiles

The median splits ordered data into two equal parts. Other **partition values** split it into more parts. **Quartiles** ($Q_1, Q_2, Q_3$) divide the data into **four** equal parts: 25% of the data lies below $Q_1$, 50% below $Q_2$ (the median) and 75% below $Q_3$. **Deciles** ($D_1, \ldots, D_9$) divide it into **ten** equal parts: 10% lies below $D_1$, 20% below $D_2$, and so on. **Percentiles** ($P_1, \ldots, P_{99}$) divide it into **a hundred** equal parts: 1% lies below $P_1$, and so on. A value below $P_5$ or above $P_{95}$ can be treated as an **outlier**. Note that $Q_2 = D_5 = P_{50} =$ median.

| Data type | Quartiles | Deciles | Percentiles |
|---|---|---|---|
| **Ungrouped** (ordered) | $Q_j = \left(\frac{j(N+1)}{4}\right)^{\text{th}}$ value | $D_j = \left(\frac{j(N+1)}{10}\right)^{\text{th}}$ value | $P_j = \left(\frac{j(N+1)}{100}\right)^{\text{th}}$ value |
| **Discrete grouped** (use C.F.) | $Q_j = \left(\frac{jN}{4}\right)^{\text{th}}$ value | $D_j = \left(\frac{jN}{10}\right)^{\text{th}}$ value | $P_j = \left(\frac{jN}{100}\right)^{\text{th}}$ value |
| **Grouped** | $Q_j = l + \frac{h}{f}\left(\frac{jN}{4} - C\right)$ | $D_j = l + \frac{h}{f}\left(\frac{jN}{10} - C\right)$ | $P_j = l + \frac{h}{f}\left(\frac{jN}{100} - C\right)$ |

When a position is not a whole number (such as the 2.4th value), **interpolate**: take the lower value and add the decimal part of the gap to the next value.

**Ungrouped example (a):** find $Q_1$, $D_3$ and $P_{20}$ for 3, 13, 11, 11, 5, 4, 2. Ordered: 2, 3, 4, 5, 11, 11, 13 ($N = 7$).

$Q_1 = \left(\frac{1 \times 8}{4}\right)^{\text{th}} = 2\text{nd value} = 3$

$D_3 = \left(\frac{3 \times 8}{10}\right)^{\text{th}} = 2.4\text{th value} = 3 + 0.4(4 - 3) = 3.4$

$P_{20} = \left(\frac{20 \times 8}{100}\right)^{\text{th}} = 1.6\text{th value} = 2 + 0.6(3 - 2) = 2.6$

**Ungrouped example (b):** find $Q_2$, $D_6$ and $P_{45}$ for 85, 96, 76, 108, 85, 80, 100, 85, 70, 95. Ordered: 70, 76, 80, 85, 85, 85, 95, 96, 100, 108 ($N = 10$).

$Q_2 = 5.5\text{th value} = 85 + 0.5(85 - 85) = 85$

$D_6 = 6.6\text{th value} = 85 + 0.6(95 - 85) = 91$

$P_{45} = 4.95\text{th value} = 85 + 0.95(85 - 85) = 85$

**Discrete example:** for the discrete table ($N = 50$; C.F. 4, 10, 20, 32, 40, 47, 50):

$Q_3 = \left(\frac{3 \times 50}{4}\right)^{\text{th}} = 37.5\text{th value} = 10$ (values 33–40 are 10)

$D_9 = 45\text{th value} = 12$ (values 41–47 are 12)

$P_{57} = 28.5\text{th value} = 8$ (values 21–32 are 8)

**Grouped example:** for the grouped table above ($N = 30$):

$Q_3$: $\frac{3 \times 30}{4} = 22.5$ lies in the 5th class (29.5–34.5), so $Q_3 = 29.5 + \frac{5}{7}(22.5 - 18) = 32.71$

$D_5$: $\frac{5 \times 30}{10} = 15$ lies in the 4th class (24.5–29.5), so $D_5 = 24.5 + \frac{5}{5}(15 - 13) = 26.5$ (the same as the median)

$P_{77}$: $\frac{77 \times 30}{100} = 23.1$ lies in the 5th class, so $P_{77} = 29.5 + \frac{5}{7}(23.1 - 18) = 33.14$

### Finding the median graphically

**Step 1:** draw the **ogive**, with the variable on the X-axis and cumulative frequency on the Y-axis. **Step 2:** find $\frac{N}{2}$. **Step 3:** locate it on the Y-axis and draw a line **parallel to the X-axis** until it meets the ogive. **Step 4:** from that point, **drop a perpendicular** to the X-axis. Where it lands is the **median**. Quartiles, deciles and percentiles are found the same way, starting from $\frac{N}{4}$, $\frac{3N}{4}$ and so on.

<figure class="diagram"><svg style="--dg-min:420px" class="dg" viewBox="0 0 600 320" role="img" aria-labelledby="s3og-t"><title id="s3og-t">Reading the median and quartiles from an ogive</title><line class="ch-grid" x1="56" y1="274" x2="580" y2="274"/><text class="ch-small" x="48" y="274" text-anchor="end">0</text><line class="ch-grid" x1="56" y1="231.7" x2="580" y2="231.7"/><text class="ch-small" x="48" y="231.7" text-anchor="end">5</text><line class="ch-grid" x1="56" y1="189.3" x2="580" y2="189.3"/><text class="ch-small" x="48" y="189.3" text-anchor="end">10</text><line class="ch-grid" x1="56" y1="147" x2="580" y2="147"/><text class="ch-small" x="48" y="147" text-anchor="end">15</text><line class="ch-grid" x1="56" y1="104.7" x2="580" y2="104.7"/><text class="ch-small" x="48" y="104.7" text-anchor="end">20</text><line class="ch-grid" x1="56" y1="62.3" x2="580" y2="62.3"/><text class="ch-small" x="48" y="62.3" text-anchor="end">25</text><line class="ch-grid" x1="56" y1="20" x2="580" y2="20"/><text class="ch-small" x="48" y="20" text-anchor="end">30</text><path class="ch-axis" d="M56,14 L56,274 L586,274"/><line class="ch-axis" x1="56" y1="274" x2="56" y2="279"/><text class="ch-small" x="56" y="292" text-anchor="middle">9.5</text><line class="ch-axis" x1="140.8" y1="274" x2="140.8" y2="279"/><text class="ch-small" x="140.8" y="292" text-anchor="middle">14.5</text><line class="ch-axis" x1="225.6" y1="274" x2="225.6" y2="279"/><text class="ch-small" x="225.6" y="292" text-anchor="middle">19.5</text><line class="ch-axis" x1="310.4" y1="274" x2="310.4" y2="279"/><text class="ch-small" x="310.4" y="292" text-anchor="middle">24.5</text><line class="ch-axis" x1="395.2" y1="274" x2="395.2" y2="279"/><text class="ch-small" x="395.2" y="292" text-anchor="middle">29.5</text><line class="ch-axis" x1="479.9" y1="274" x2="479.9" y2="279"/><text class="ch-small" x="479.9" y="292" text-anchor="middle">34.5</text><line class="ch-axis" x1="564.7" y1="274" x2="564.7" y2="279"/><text class="ch-small" x="564.7" y="292" text-anchor="middle">39.5</text><text class="dg-t-muted" x="318" y="314" text-anchor="middle">Marks, upper class boundaries</text><text class="dg-t-muted" transform="translate(14,147) rotate(-90)" text-anchor="middle">Cumulative frequency</text><polyline class="ch-s1" points="56,274 140.8,248.6 225.6,214.7 310.4,163.9 395.2,121.6 479.9,62.3 564.7,20"/><circle class="ch-1" cx="56" cy="274" r="4"/><circle class="ch-1" cx="140.8" cy="248.6" r="4"/><text class="ch-small" x="134.8" y="238.6" text-anchor="end">3</text><circle class="ch-1" cx="225.6" cy="214.7" r="4"/><text class="ch-small" x="219.6" y="204.7" text-anchor="end">7</text><circle class="ch-1" cx="310.4" cy="163.9" r="4"/><text class="ch-small" x="304.4" y="153.9" text-anchor="end">13</text><circle class="ch-1" cx="395.2" cy="121.6" r="4"/><text class="ch-small" x="389.2" y="111.6" text-anchor="end">18</text><circle class="ch-1" cx="479.9" cy="62.3" r="4"/><text class="ch-small" x="473.9" y="52.3" text-anchor="end">25</text><circle class="ch-1" cx="564.7" cy="20" r="4"/><text class="ch-small" x="558.7" y="10" text-anchor="end">30</text><polyline class="ch-read" points="56,210.5 232.7,210.5 232.7,274"/><text class="ch-red" x="236.7" y="266">Q1</text><polyline class="ch-read" points="56,147 344.3,147 344.3,274"/><text class="ch-red" x="348.3" y="266">Me</text><polyline class="ch-read" points="56,83.5 449.6,83.5 449.6,274"/><text class="ch-red" x="453.6" y="266">Q3</text></svg><figcaption>Ogive of the grouped marks (drawn with straight segments). Across from N/4 = 7.5, N/2 = 15 and 3N/4 = 22.5, then down: Q1 ≈ 19.92, Me = 26.5, Q3 ≈ 32.71.</figcaption></figure>

## Mode

The **mode** is the value that occurs **most frequently** in a data set.

**Ungrouped data:** in 5, 3, 9, 2, 7, 5, 8, the value 5 occurs twice and every other value once, so the **mode is 5**. A data set **may have no mode** or **more than one**. In 40, 44, 57, 78, 84, every value occurs once, so there is **no mode**. In 3, 4, 5, 5, 4, 2, 1, both 4 and 5 occur twice, so the **modes are 4 and 5**. In 8, 8, 8, 8, 8, the slides say there is **no mode**, because no value occurs more often than any other (some textbooks call 8 the mode here, so follow your teacher's convention). A data set with **one** mode is **unimodal**, with **two** modes **bimodal**, and with **several** modes **multimodal**.

**Discrete grouped data:** the mode is the value with the **highest frequency**. In the discrete table the highest frequency is 12, at $x = 8$, so the **mode is 8**.

**Grouped data:** first find the **modal class**, the class with the highest frequency (by inspection, or using grouping and analysis tables). Then:

$M_o = l + \dfrac{\Delta_1}{\Delta_1 + \Delta_2} \times h$

where $l$ = lower class boundary of the modal class, $h$ = class size, $\Delta_1$ = modal class frequency **minus** the frequency of the class **before** it, and $\Delta_2$ = modal class frequency **minus** the frequency of the class **after** it.

*Example from the slides* (frequencies 3, 4, 5, 6, 7, 5 for 10–14 … 35–39): the highest frequency is 7, in the 5th class (29.5–34.5). So $l = 29.5$, $h = 5$, $\Delta_1 = 7 - 6 = 1$, $\Delta_2 = 7 - 5 = 2$:

$M_o = 29.5 + \dfrac{1}{1 + 2} \times 5 = 31.17$

Two cautions apply. (i) The formula assumes the **class intervals are equal**. If they aren't, make them equal first, assuming the frequencies are spread evenly within each class. (ii) For a **bimodal** distribution, the mode can't be found with this formula.

### Finding the mode graphically

**Step 1:** draw a **histogram**. **Step 2:** find the **highest bar**, which is the modal class. **Step 3:** join the **top corners** of the modal bar to the **adjacent bars**: the top-left corner of the modal bar to the top-left corner of the next bar, and the top-right corner of the modal bar to the top-right corner of the previous bar. **Step 4:** mark where the two lines **cross**. **Step 5:** drop a **perpendicular** from that point to the X-axis. **Step 6:** where it meets the X-axis is the **mode**.

<figure class="diagram"><svg style="--dg-min:420px" class="dg" viewBox="0 0 600 320" role="img" aria-labelledby="s3mode-t"><title id="s3mode-t">Locating the mode from the histogram</title><line class="ch-grid" x1="56" y1="274" x2="580" y2="274"/><text class="ch-small" x="48" y="274" text-anchor="end">0</text><line class="ch-grid" x1="56" y1="242.2" x2="580" y2="242.2"/><text class="ch-small" x="48" y="242.2" text-anchor="end">1</text><line class="ch-grid" x1="56" y1="210.5" x2="580" y2="210.5"/><text class="ch-small" x="48" y="210.5" text-anchor="end">2</text><line class="ch-grid" x1="56" y1="178.8" x2="580" y2="178.8"/><text class="ch-small" x="48" y="178.8" text-anchor="end">3</text><line class="ch-grid" x1="56" y1="147" x2="580" y2="147"/><text class="ch-small" x="48" y="147" text-anchor="end">4</text><line class="ch-grid" x1="56" y1="115.2" x2="580" y2="115.2"/><text class="ch-small" x="48" y="115.2" text-anchor="end">5</text><line class="ch-grid" x1="56" y1="83.5" x2="580" y2="83.5"/><text class="ch-small" x="48" y="83.5" text-anchor="end">6</text><line class="ch-grid" x1="56" y1="51.8" x2="580" y2="51.8"/><text class="ch-small" x="48" y="51.8" text-anchor="end">7</text><line class="ch-grid" x1="56" y1="20" x2="580" y2="20"/><text class="ch-small" x="48" y="20" text-anchor="end">8</text><path class="ch-axis" d="M56,14 L56,274 L586,274"/><line class="ch-axis" x1="121.5" y1="274" x2="121.5" y2="279"/><text class="ch-small" x="121.5" y="292" text-anchor="middle">9.5</text><line class="ch-axis" x1="187" y1="274" x2="187" y2="279"/><text class="ch-small" x="187" y="292" text-anchor="middle">14.5</text><line class="ch-axis" x1="252.5" y1="274" x2="252.5" y2="279"/><text class="ch-small" x="252.5" y="292" text-anchor="middle">19.5</text><line class="ch-axis" x1="318" y1="274" x2="318" y2="279"/><text class="ch-small" x="318" y="292" text-anchor="middle">24.5</text><line class="ch-axis" x1="383.5" y1="274" x2="383.5" y2="279"/><text class="ch-small" x="383.5" y="292" text-anchor="middle">29.5</text><line class="ch-axis" x1="449" y1="274" x2="449" y2="279"/><text class="ch-small" x="449" y="292" text-anchor="middle">34.5</text><line class="ch-axis" x1="514.5" y1="274" x2="514.5" y2="279"/><text class="ch-small" x="514.5" y="292" text-anchor="middle">39.5</text><text class="dg-t-muted" x="318" y="314" text-anchor="middle">Marks, class boundaries</text><text class="dg-t-muted" transform="translate(14,147) rotate(-90)" text-anchor="middle">Frequency</text><rect class="ch-bar" x="121.5" y="178.8" width="65.5" height="95.2"/><text class="ch-small" x="154.2" y="194.8" text-anchor="middle">3</text><rect class="ch-bar" x="187" y="147" width="65.5" height="127"/><text class="ch-small" x="219.8" y="163" text-anchor="middle">4</text><rect class="ch-bar" x="252.5" y="115.2" width="65.5" height="158.8"/><text class="ch-small" x="285.2" y="131.2" text-anchor="middle">5</text><rect class="ch-bar" x="318" y="83.5" width="65.5" height="190.5"/><text class="ch-small" x="350.8" y="99.5" text-anchor="middle">6</text><rect class="ch-bar" x="383.5" y="51.8" width="65.5" height="222.2"/><text class="ch-small" x="416.2" y="67.8" text-anchor="middle">7</text><rect class="ch-bar" x="449" y="115.2" width="65.5" height="158.8"/><text class="ch-small" x="481.8" y="131.2" text-anchor="middle">5</text><line class="ch-s4" x1="383.5" y1="51.8" x2="449" y2="115.2"/><line class="ch-s4" x1="449" y1="51.8" x2="383.5" y2="83.5"/><line class="ch-read" x1="405.3" y1="72.9" x2="405.3" y2="274"/><text class="ch-red" x="405.3" y="268" text-anchor="start" dx="4">Mo ≈ 31.17</text></svg><ul class="dg-legend"><li><span class="dg-swatch plain"></span>histogram</li><li><span class="dg-swatch ch-4"></span>crossing lines locate the mode</li></ul><figcaption>Mode from the histogram: the crossing lines in the modal bar (29.5–34.5) drop onto Mo ≈ 31.17.</figcaption></figure>

## Where the averages lie on a frequency curve

The shape of a distribution decides where the mean, median and mode fall. In a **symmetric distribution**, all three are **equal** and sit at the peak. In a **positively skewed** distribution (a long tail to the **right**), the order is **mode < median < mean**, because the tail pulls the mean to the right. In a **negatively skewed** distribution (a long tail to the **left**), the order is **mean < median < mode**.

<figure class="diagram"><svg style="--dg-min:400px" class="dg" viewBox="0 0 560 230" role="img" aria-labelledby="possk-t"><title id="possk-t">Positively skewed curve</title><line class="ch-axis" x1="30" y1="190" x2="540" y2="190"/><polyline class="ch-s1" points="40,190 44,187.1 48,181.6 52,174.8 56,167.2 60,159.2 64,150.9 68,142.6 72,134.4 76,126.4 80,118.7 84,111.3 88,104.3 92,97.8 96,91.6 100,85.9 104,80.7 108,75.9 112,71.6 116,67.7 120,64.2 124,61.2 128,58.5 132,56.3 136,54.4 140,52.9 144,51.7 148,50.8 152,50.3 156,50 160,50 164,50.2 168,50.7 172,51.4 176,52.3 180,53.3 184,54.6 188,56 192,57.5 196,59.2 200,60.9 204,62.8 208,64.8 212,66.8 216,69 220,71.1 224,73.4 228,75.7 232,78 236,80.3 240,82.7 244,85.1 248,87.5 252,89.9 256,92.3 260,94.7 264,97.1 268,99.4 272,101.8 276,104.1 280,106.4 284,108.7 288,111 292,113.2 296,115.4 300,117.5 304,119.7 308,121.8 312,123.8 316,125.8 320,127.8 324,129.7 328,131.6 332,133.4 336,135.2 340,137 344,138.7 348,140.4 352,142 356,143.6 360,145.2 364,146.7 368,148.2 372,149.6 376,151 380,152.3 384,153.6 388,154.9 392,156.2 396,157.4 400,158.5 404,159.6 408,160.7 412,161.8 416,162.8 420,163.8 424,164.8 428,165.7 432,166.6 436,167.5 440,168.3 444,169.1 448,169.9 452,170.7 456,171.4 460,172.1 464,172.8 468,173.5 472,174.1 476,174.7 480,175.3 484,175.9 488,176.4 492,177 496,177.5 500,178 504,178.4 508,178.9 512,179.3 516,179.8 520,180.2"/><line class="ch-read" x1="160" y1="50" x2="160" y2="190"/><text class="ch-small" x="160" y="208" text-anchor="middle">Mode</text><line class="ch-read" x1="194" y1="57.5" x2="194" y2="190"/><text class="ch-small" x="194" y="208" text-anchor="middle">Median</text><line class="ch-read" x1="230" y1="75.7" x2="230" y2="190"/><text class="ch-small" x="230" y="208" text-anchor="middle">Mean</text><text class="dg-t-strong" x="280.0" y="22" text-anchor="middle">Positively skewed (tail to the right)</text></svg><figcaption>Positively skewed: mode &lt; median &lt; mean.</figcaption></figure>

<figure class="diagram"><svg style="--dg-min:400px" class="dg" viewBox="0 0 560 230" role="img" aria-labelledby="symsk-t"><title id="symsk-t">Symmetric curve</title><line class="ch-axis" x1="30" y1="190" x2="540" y2="190"/><polyline class="ch-s1" points="40,190 44,190 48,190 52,190 56,190 60,190 64,190 68,190 72,190 76,190 80,190 84,190 88,190 92,189.9 96,189.9 100,189.9 104,189.8 108,189.8 112,189.7 116,189.6 120,189.5 124,189.3 128,189.1 132,188.8 136,188.4 140,188 144,187.5 148,186.8 152,186 156,185 160,183.8 164,182.5 168,180.8 172,178.9 176,176.6 180,174 184,171.1 188,167.7 192,163.9 196,159.7 200,155.1 204,150 208,144.5 212,138.7 216,132.4 220,125.9 224,119.1 228,112.1 232,105.1 236,98 240,91.1 244,84.3 248,77.9 252,71.9 256,66.5 260,61.6 264,57.6 268,54.3 272,51.9 276,50.5 280,50 284,50.5 288,51.9 292,54.3 296,57.6 300,61.6 304,66.5 308,71.9 312,77.9 316,84.3 320,91.1 324,98 328,105.1 332,112.1 336,119.1 340,125.9 344,132.4 348,138.7 352,144.5 356,150 360,155.1 364,159.7 368,163.9 372,167.7 376,171.1 380,174 384,176.6 388,178.9 392,180.8 396,182.5 400,183.8 404,185 408,186 412,186.8 416,187.5 420,188 424,188.4 428,188.8 432,189.1 436,189.3 440,189.5 444,189.6 448,189.7 452,189.8 456,189.8 460,189.9 464,189.9 468,189.9 472,190 476,190 480,190 484,190 488,190 492,190 496,190 500,190 504,190 508,190 512,190 516,190 520,190"/><line class="ch-read" x1="280" y1="50" x2="280" y2="190"/><text class="ch-small" x="280" y="208" text-anchor="middle">Mean = Median = Mode</text><text class="dg-t-strong" x="280.0" y="22" text-anchor="middle">Symmetric</text></svg><figcaption>Symmetric: mean = median = mode.</figcaption></figure>

<figure class="diagram"><svg style="--dg-min:400px" class="dg" viewBox="0 0 560 230" role="img" aria-labelledby="negsk-t"><title id="negsk-t">Negatively skewed curve</title><line class="ch-axis" x1="30" y1="190" x2="540" y2="190"/><polyline class="ch-s1" points="40,180.2 44,179.8 48,179.3 52,178.9 56,178.4 60,178 64,177.5 68,177 72,176.4 76,175.9 80,175.3 84,174.7 88,174.1 92,173.5 96,172.8 100,172.1 104,171.4 108,170.7 112,169.9 116,169.1 120,168.3 124,167.5 128,166.6 132,165.7 136,164.8 140,163.8 144,162.8 148,161.8 152,160.7 156,159.6 160,158.5 164,157.4 168,156.2 172,154.9 176,153.6 180,152.3 184,151 188,149.6 192,148.2 196,146.7 200,145.2 204,143.6 208,142 212,140.4 216,138.7 220,137 224,135.2 228,133.4 232,131.6 236,129.7 240,127.8 244,125.8 248,123.8 252,121.8 256,119.7 260,117.5 264,115.4 268,113.2 272,111 276,108.7 280,106.4 284,104.1 288,101.8 292,99.4 296,97.1 300,94.7 304,92.3 308,89.9 312,87.5 316,85.1 320,82.7 324,80.3 328,78 332,75.7 336,73.4 340,71.1 344,69 348,66.8 352,64.8 356,62.8 360,60.9 364,59.2 368,57.5 372,56 376,54.6 380,53.3 384,52.3 388,51.4 392,50.7 396,50.2 400,50 404,50 408,50.3 412,50.8 416,51.7 420,52.9 424,54.4 428,56.3 432,58.5 436,61.2 440,64.2 444,67.7 448,71.6 452,75.9 456,80.7 460,85.9 464,91.6 468,97.8 472,104.3 476,111.3 480,118.7 484,126.4 488,134.4 492,142.6 496,150.9 500,159.2 504,167.2 508,174.8 512,181.6 516,187.1 520,190"/><line class="ch-read" x1="330" y1="78" x2="330" y2="190"/><text class="ch-small" x="330" y="208" text-anchor="middle">Mean</text><line class="ch-read" x1="366" y1="59.2" x2="366" y2="190"/><text class="ch-small" x="366" y="208" text-anchor="middle">Median</text><line class="ch-read" x1="400" y1="50" x2="400" y2="190"/><text class="ch-small" x="400" y="208" text-anchor="middle">Mode</text><text class="dg-t-strong" x="280.0" y="22" text-anchor="middle">Negatively skewed (tail to the left)</text></svg><figcaption>Negatively skewed: mean &lt; median &lt; mode.</figcaption></figure>

---

## Revision

### Key terms

| Term | Meaning |
|---|---|
| **Measure of central tendency (average)** | A single central value representing a data set; also a measure of location |
| **Arithmetic mean** | Sum of values ÷ number of values |
| **Geometric mean** | $N$-th root of the product of $N$ positive values; for growth rates |
| **Harmonic mean** | Reciprocal of the mean of reciprocals; for rates such as speed |
| **Weighted mean** | Mean where each value has a weight showing its importance |
| **Median** | The middle value of ordered data |
| **Quartiles / deciles / percentiles** | Values dividing ordered data into 4 / 10 / 100 equal parts |
| **Mode** | The most frequent value |
| **Unimodal / bimodal / multimodal** | One / two / several modes |
| **Median class / modal class** | The class containing the $\frac{N}{2}$th value / the class with the highest frequency |

### Formula sheet

| Measure | Ungrouped | Discrete / grouped |
|---|---|---|
| **A.M.** | $\dfrac{\sum x_i}{N}$ | $\dfrac{\sum f_ix_i}{\sum f_i}$ |
| **G.M.** | $10^{\frac{\sum \log x_i}{N}}$ | $10^{\frac{\sum f_i \log x_i}{\sum f_i}}$ |
| **H.M.** | $\dfrac{N}{\sum \frac{1}{x_i}}$ | $\dfrac{\sum f_i}{\sum \frac{f_i}{x_i}}$ |
| **Weighted mean** | $\dfrac{\sum x_iw_i}{\sum w_i}$ | — |
| **Median** | $\left(\frac{N+1}{2}\right)$th value (odd); average of $\frac{N}{2}$th and $\left(\frac{N}{2}+1\right)$th (even) | Grouped: $l + \frac{h}{f}\left(\frac{N}{2} - C\right)$ |
| **Quartile $Q_j$** | $\left(\frac{j(N+1)}{4}\right)$th value | Discrete: $\left(\frac{jN}{4}\right)$th value; grouped: $l + \frac{h}{f}\left(\frac{jN}{4} - C\right)$ |
| **Decile $D_j$** | $\left(\frac{j(N+1)}{10}\right)$th value | Discrete: $\left(\frac{jN}{10}\right)$th; grouped: $l + \frac{h}{f}\left(\frac{jN}{10} - C\right)$ |
| **Percentile $P_j$** | $\left(\frac{j(N+1)}{100}\right)$th value | Discrete: $\left(\frac{jN}{100}\right)$th; grouped: $l + \frac{h}{f}\left(\frac{jN}{100} - C\right)$ |
| **Mode** | Most frequent value | Discrete: value with highest $f$; grouped: $l + \frac{\Delta_1}{\Delta_1 + \Delta_2} h$ |

**Relations:** A.M. ≥ G.M. ≥ H.M.; G.M.² = A.M. × H.M. exactly for two numbers; $Q_2 = D_5 = P_{50} =$ median.

### Results of the slide examples

| Data set | A.M. | G.M. | H.M. | Median | Mode |
|---|---|---|---|---|---|
| Ungrouped (5, 3, 9, 2, 7, 5, 8) | 5.57 | 4.98 | 4.34 | 5 | 5 |
| Discrete (N = 50) | 7.88 | 7.056 | 6.05 | 8 | 8 |
| Grouped (N = 30) | 26 | 24.64 | 23.13 | 26.5 | — |

### Shape of a distribution

| Shape | Order |
|---|---|
| Symmetric | Mean = Median = Mode |
| Positively skewed (tail right) | Mode < Median < Mean |
| Negatively skewed (tail left) | Mean < Median < Mode |

### Test yourself

<details>
<summary>When should you use the geometric mean instead of the arithmetic mean?</summary>

When values combine multiplicatively, such as growth rates, investment returns over time, or anything with compounding.

</details>

<details>
<summary>Find the median of 12, 7, 3, 9, 15, 10.</summary>

Ordered: 3, 7, 9, 10, 12, 15. With $N = 6$ (even), the median $= \frac{9 + 10}{2} = 9.5$.

</details>

<details>
<summary>A grouped table has $N = 40$. The median class is 20–30 (boundaries 20 and 30), with frequency 12, and the C.F. before it is 15. Find the median.</summary>

$M_e = 20 + \frac{10}{12}(20 - 15) = 20 + 4.17 = 24.17$.

</details>

<details>
<summary>The modal class is 40–50 with frequency 20; the class before has 14 and the class after has 16. Find the mode.</summary>

$\Delta_1 = 20 - 14 = 6$, $\Delta_2 = 20 - 16 = 4$, so $M_o = 40 + \frac{6}{6 + 4} \times 10 = 46$.

</details>

<details>
<summary>Find the harmonic mean of 2, 4 and 8.</summary>

$\text{H.M.} = \dfrac{3}{\frac{1}{2} + \frac{1}{4} + \frac{1}{8}} = \dfrac{3}{0.875} = 3.43$.

</details>

<details>
<summary>In a distribution, mean = 45, median = 42 and mode = 36. What is its shape?</summary>

Mode < median < mean, so it is positively skewed (tail to the right).

</details>
