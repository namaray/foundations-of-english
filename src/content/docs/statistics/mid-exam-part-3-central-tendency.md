---
title: "Mid Exam Solutions, Part 3: Measures of Central Tendency (Q14–22)"
description: Solved sample questions 14–22 for the statistics mid exam, covering arithmetic mean, weighted mean, median, mode and quartiles for raw, discrete and grouped data, locating the median and mode graphically, and the nature (skewness) of a distribution.
sidebar:
  label: "3. Solutions: Q14–22 (averages)"
  order: 3
---

:::tip[Key formulas for this part]
**Raw data:** $\bar{x} = \dfrac{\sum x}{n}$. Median = middle value of the ordered data: the $\left(\dfrac{n+1}{2}\right)$th value. Mode = the most frequent value.

**Quartiles (ordered data):** $Q_1$ = $\left(\dfrac{n+1}{4}\right)$th value, $Q_2$ = median, $Q_3$ = $\left(\dfrac{3(n+1)}{4}\right)$th value. Interquartile range: $\text{IQR} = Q_3 - Q_1$.

**Frequency distribution:** $\bar{x} = \dfrac{\sum fx}{N}$, where $x$ = value or class midpoint.

**Weighted mean:** $\bar{x}_w = \dfrac{\sum wx}{\sum w}$. **Combined mean:** $\bar{x} = \dfrac{n_1\bar{x}_1 + n_2\bar{x}_2 + \cdots}{n_1 + n_2 + \cdots}$

**Grouped median:** $M_e = L + \dfrac{\frac{N}{2} - F}{f} \times h$, where $L$ = lower boundary of the median class, $F$ = C.F. **before** the median class, $f$ = frequency of the median class, $h$ = class width.

**Grouped mode:** $M_o = L + \dfrac{\Delta_1}{\Delta_1 + \Delta_2} \times h$, where $\Delta_1 = f_1 - f_0$ and $\Delta_2 = f_1 - f_2$ ($f_1$ = modal class frequency, $f_0$ = class before, $f_2$ = class after).

**Nature of a distribution:** mean = median = mode → **symmetric**; mean > median > mode → **positively skewed**; mean < median < mode → **negatively skewed**.
:::

## Q14. Arithmetic mean problems

**(a) The mean of 5 numbers is 64. Four of them are 62, 58, 70 and 68. Find the fifth.**

<details>
<summary>Answer</summary>

Sum of all 5 numbers $= 5 \times 64 = 320$.

Sum of the four known numbers $= 62 + 58 + 70 + 68 = 258$.

Fifth number $= 320 - 258 = \mathbf{62}$.

</details>

**(b) The mean of 50 numbers is 60. If 35 and 45 are added, what is the new mean?**

<details>
<summary>Answer</summary>

Original sum $= 50 \times 60 = 3000$. New sum $= 3000 + 35 + 45 = 3080$. New count $= 52$.

$\text{New mean} = \dfrac{3080}{52} = \mathbf{59.23}$

</details>

**(c) The mean of 10 numbers is 25. If 40 is removed, what is the new mean of the remaining 9?**

<details>
<summary>Answer</summary>

Original sum $= 10 \times 25 = 250$. New sum $= 250 - 40 = 210$.

$\text{New mean} = \dfrac{210}{9} = \mathbf{23.33}$

</details>

**(d) The mean of 7 numbers is 54. After one is removed, the mean of the remaining 6 is 52. Find the removed number.**

<details>
<summary>Answer</summary>

Sum of 7 numbers $= 7 \times 54 = 378$. Sum of the remaining 6 $= 6 \times 52 = 312$.

Removed number $= 378 - 312 = \mathbf{66}$.

</details>

## Q15. Daily ticket sales (raw data)

Data: 52, 73, 34, 85, 62, 79, 89, 50, 45, 83

**(i) Find the mean, median, mode and quartiles.**

<details>
<summary>Answer</summary>

**Ordered data** ($n = 10$): 34, 45, 50, 52, 62, 73, 79, 83, 85, 89

**Mean:**
$\bar{x} = \dfrac{34 + 45 + 50 + 52 + 62 + 73 + 79 + 83 + 85 + 89}{10} = \dfrac{652}{10} = \mathbf{65.2}$

**Median:** $n = 10$ is even, so the median is the average of the 5th and 6th values.
$M_e = \dfrac{62 + 73}{2} = \mathbf{67.5}$

**Mode:** every value appears only once, so there is **no mode**. (If an estimate is needed, the empirical formula gives $M_o \approx 3M_e - 2\bar{x} = 3(67.5) - 2(65.2) = 72.1$.)

**Quartiles:**
$Q_1$ = $\left(\dfrac{10+1}{4}\right)$th $= 2.75$th value $= 45 + 0.75(50 - 45) = \mathbf{48.75}$

$Q_2$ = median $= \mathbf{67.5}$

$Q_3$ = $\left(\dfrac{3(10+1)}{4}\right)$th $= 8.25$th value $= 83 + 0.25(85 - 83) = \mathbf{83.5}$

(Some teachers find $Q_1$ and $Q_3$ as the medians of the lower and upper halves instead, which gives $Q_1 = 50$ and $Q_3 = 83$. Use the method from your class.)

</details>

**(ii) Nature of the data and a rough sketch.**

<details>
<summary>Answer</summary>

Mean (65.2) < median (67.5), and the estimated mode (72.1) is larger still: mean < median < mode. The data is **negatively skewed** (skewed to the left): most values are high, with a few low values (34, 45) pulling the mean down. You can also see it in the quartiles: $Q_2 - Q_1 = 18.75$ is larger than $Q_3 - Q_2 = 16$, so the lower half is more spread out.

<figure class="diagram"><svg style="--dg-min:400px" class="dg" viewBox="0 0 560 230" role="img" aria-labelledby="q15sk-t"><title id="q15sk-t">Negatively skewed curve</title><line class="ch-axis" x1="30" y1="190" x2="540" y2="190"/><polyline class="ch-s1" points="40,180.2 44,179.8 48,179.3 52,178.9 56,178.4 60,178 64,177.5 68,177 72,176.4 76,175.9 80,175.3 84,174.7 88,174.1 92,173.5 96,172.8 100,172.1 104,171.4 108,170.7 112,169.9 116,169.1 120,168.3 124,167.5 128,166.6 132,165.7 136,164.8 140,163.8 144,162.8 148,161.8 152,160.7 156,159.6 160,158.5 164,157.4 168,156.2 172,154.9 176,153.6 180,152.3 184,151 188,149.6 192,148.2 196,146.7 200,145.2 204,143.6 208,142 212,140.4 216,138.7 220,137 224,135.2 228,133.4 232,131.6 236,129.7 240,127.8 244,125.8 248,123.8 252,121.8 256,119.7 260,117.5 264,115.4 268,113.2 272,111 276,108.7 280,106.4 284,104.1 288,101.8 292,99.4 296,97.1 300,94.7 304,92.3 308,89.9 312,87.5 316,85.1 320,82.7 324,80.3 328,78 332,75.7 336,73.4 340,71.1 344,69 348,66.8 352,64.8 356,62.8 360,60.9 364,59.2 368,57.5 372,56 376,54.6 380,53.3 384,52.3 388,51.4 392,50.7 396,50.2 400,50 404,50 408,50.3 412,50.8 416,51.7 420,52.9 424,54.4 428,56.3 432,58.5 436,61.2 440,64.2 444,67.7 448,71.6 452,75.9 456,80.7 460,85.9 464,91.6 468,97.8 472,104.3 476,111.3 480,118.7 484,126.4 488,134.4 492,142.6 496,150.9 500,159.2 504,167.2 508,174.8 512,181.6 516,187.1 520,190"/><line class="ch-read" x1="330" y1="78" x2="330" y2="190"/><text class="ch-small" x="330" y="208" text-anchor="middle">Mean</text><line class="ch-read" x1="366" y1="59.2" x2="366" y2="190"/><text class="ch-small" x="366" y="208" text-anchor="middle">Median</text><line class="ch-read" x1="400" y1="50" x2="400" y2="190"/><text class="ch-small" x="400" y="208" text-anchor="middle">Mode</text><text class="dg-t-strong" x="280.0" y="22" text-anchor="middle">Negatively skewed (tail to the left)</text></svg><figcaption>Rough sketch: mean (65.2) &lt; median (67.5), so the tail stretches to the left.</figcaption></figure>

</details>

## Q16. Dropped support calls (discrete frequency distribution)

| Dropped calls per day ($x$) | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Frequency ($f$) | 3 | 5 | 7 | 3 | 1 | 1 |

**(i) Find the mean, median, mode and quartiles.**

<details>
<summary>Answer</summary>

| $x$ | $f$ | $fx$ | C.F. |
|---|---|---|---|
| 0 | 3 | 0 | 3 |
| 1 | 5 | 5 | 8 |
| 2 | 7 | 14 | 15 |
| 3 | 3 | 9 | 18 |
| 4 | 1 | 4 | 19 |
| 5 | 1 | 5 | 20 |
| **Total** | **N = 20** | **37** | |

**Mean:** $\bar{x} = \dfrac{\sum fx}{N} = \dfrac{37}{20} = \mathbf{1.85}$ calls per day.

**Median:** $N = 20$ is even, so the median is the average of the 10th and 11th values. From the C.F. column, values 9 to 15 are all 2, so the 10th and 11th are both 2.
$M_e = \dfrac{2 + 2}{2} = \mathbf{2}$

**Mode:** the highest frequency (7) is at $x = 2$, so $M_o = \mathbf{2}$.

**Quartiles:**
$Q_1$ = $\left(\dfrac{20+1}{4}\right)$th $= 5.25$th value. Values 4 to 8 are all 1, so $Q_1 = \mathbf{1}$.

$Q_2$ = median $= \mathbf{2}$

$Q_3$ = $\left(\dfrac{3(20+1)}{4}\right)$th $= 15.75$th value. The 15th value is 2 and the 16th is 3, so $Q_3 = 2 + 0.75(3 - 2) = \mathbf{2.75}$.

</details>

**(ii) Nature of the data and a rough sketch.**

<details>
<summary>Answer</summary>

Mean (1.85) is only slightly less than the median (2) and the mode (2), so the three measures are **almost equal** and the distribution is **nearly symmetric**. Strictly by the rule (mean < median = mode), it is **very slightly negatively skewed**.

Note: the bar graph itself has a short tail to the **right** (only one day each with 4 and 5 calls). With small whole-number data like this, the mean–median–mode rule and the shape of the graph can disagree slightly. In the exam, state the rule result and say the distribution is close to symmetric.

<figure class="diagram"><svg style="--dg-min:420px" class="dg" viewBox="0 0 600 300" role="img" aria-labelledby="q16bar-t"><title id="q16bar-t">Dropped calls per day</title><line class="ch-grid" x1="56" y1="254" x2="580" y2="254"/><text class="ch-small" x="48" y="254" text-anchor="end">0</text><line class="ch-grid" x1="56" y1="224.8" x2="580" y2="224.8"/><text class="ch-small" x="48" y="224.8" text-anchor="end">1</text><line class="ch-grid" x1="56" y1="195.5" x2="580" y2="195.5"/><text class="ch-small" x="48" y="195.5" text-anchor="end">2</text><line class="ch-grid" x1="56" y1="166.2" x2="580" y2="166.2"/><text class="ch-small" x="48" y="166.2" text-anchor="end">3</text><line class="ch-grid" x1="56" y1="137" x2="580" y2="137"/><text class="ch-small" x="48" y="137" text-anchor="end">4</text><line class="ch-grid" x1="56" y1="107.8" x2="580" y2="107.8"/><text class="ch-small" x="48" y="107.8" text-anchor="end">5</text><line class="ch-grid" x1="56" y1="78.5" x2="580" y2="78.5"/><text class="ch-small" x="48" y="78.5" text-anchor="end">6</text><line class="ch-grid" x1="56" y1="49.2" x2="580" y2="49.2"/><text class="ch-small" x="48" y="49.2" text-anchor="end">7</text><line class="ch-grid" x1="56" y1="20" x2="580" y2="20"/><text class="ch-small" x="48" y="20" text-anchor="end">8</text><path class="ch-axis" d="M56,14 L56,254 L586,254"/><text class="dg-t-muted" x="318" y="294" text-anchor="middle">Dropped calls per day (x)</text><text class="dg-t-muted" transform="translate(14,137) rotate(-90)" text-anchor="middle">Frequency (f)</text><rect class="ch-bar" x="73.5" y="166.2" width="52.4" height="87.8" rx="2"/><text class="ch-small" x="99.7" y="157.2" text-anchor="middle">3</text><text class="ch-small" x="99.7" y="272" text-anchor="middle">0</text><rect class="ch-bar" x="160.8" y="107.8" width="52.4" height="146.2" rx="2"/><text class="ch-small" x="187" y="98.8" text-anchor="middle">5</text><text class="ch-small" x="187" y="272" text-anchor="middle">1</text><rect class="ch-bar" x="248.1" y="49.2" width="52.4" height="204.8" rx="2"/><text class="ch-small" x="274.3" y="40.2" text-anchor="middle">7</text><text class="ch-small" x="274.3" y="272" text-anchor="middle">2</text><rect class="ch-bar" x="335.5" y="166.2" width="52.4" height="87.8" rx="2"/><text class="ch-small" x="361.7" y="157.2" text-anchor="middle">3</text><text class="ch-small" x="361.7" y="272" text-anchor="middle">3</text><rect class="ch-bar" x="422.8" y="224.8" width="52.4" height="29.2" rx="2"/><text class="ch-small" x="449" y="215.8" text-anchor="middle">1</text><text class="ch-small" x="449" y="272" text-anchor="middle">4</text><rect class="ch-bar" x="510.1" y="224.8" width="52.4" height="29.2" rx="2"/><text class="ch-small" x="536.3" y="215.8" text-anchor="middle">1</text><text class="ch-small" x="536.3" y="272" text-anchor="middle">5</text></svg><figcaption>Bar graph of the frequency distribution. The peak is at 2 dropped calls, with a short tail at 4 and 5.</figcaption></figure>

</details>

## Q17. Distances run by athletes (grouped data)

| Distance (km) | 30–40 | 40–50 | 50–60 | 60–70 | 70–80 | 80–90 |
|---|---|---|---|---|---|---|
| No. of athletes | 2 | 4 | 7 | 12 | 9 | 6 |

**(i) Find the mean, median and mode.**

<details>
<summary>Answer</summary>

| Class | $f$ | Midpoint $x$ | $fx$ | C.F. |
|---|---|---|---|---|
| 30–40 | 2 | 35 | 70 | 2 |
| 40–50 | 4 | 45 | 180 | 6 |
| 50–60 | 7 | 55 | 385 | 13 |
| 60–70 | 12 | 65 | 780 | 25 |
| 70–80 | 9 | 75 | 675 | 34 |
| 80–90 | 6 | 85 | 510 | 40 |
| **Total** | **N = 40** | | **2600** | |

**Mean:** $\bar{x} = \dfrac{\sum fx}{N} = \dfrac{2600}{40} = \mathbf{65}$ km.

**Median:** $\dfrac{N}{2} = 20$. The first C.F. ≥ 20 is 25, so the **median class is 60–70**, with $L = 60$, $F = 13$, $f = 12$, $h = 10$.

$M_e = 60 + \dfrac{20 - 13}{12} \times 10 = 60 + 5.83 = \mathbf{65.83}$ km

**Mode:** the highest frequency is 12, so the **modal class is 60–70**, with $L = 60$, $f_1 = 12$, $f_0 = 7$, $f_2 = 9$, $h = 10$.

$\Delta_1 = 12 - 7 = 5$, $\Delta_2 = 12 - 9 = 3$

$M_o = 60 + \dfrac{5}{5 + 3} \times 10 = 60 + 6.25 = \mathbf{66.25}$ km

</details>

**(ii) Locate the median and mode graphically.**

<details>
<summary>Answer</summary>

**Mode from the histogram:** draw the histogram. In the tallest (modal) bar, join its **top-left corner** to the **top-left corner of the next bar**, and its **top-right corner** to the **top-right corner of the previous bar**. Drop a perpendicular from the point where the two lines cross onto the x-axis. It meets the axis at **Mo ≈ 66.25**.

<figure class="diagram"><svg style="--dg-min:420px" class="dg" viewBox="0 0 600 320" role="img" aria-labelledby="q17mode-t"><title id="q17mode-t">Locating the mode from the histogram</title><line class="ch-grid" x1="56" y1="274" x2="580" y2="274"/><text class="ch-small" x="48" y="274" text-anchor="end">0</text><line class="ch-grid" x1="56" y1="237.7" x2="580" y2="237.7"/><text class="ch-small" x="48" y="237.7" text-anchor="end">2</text><line class="ch-grid" x1="56" y1="201.4" x2="580" y2="201.4"/><text class="ch-small" x="48" y="201.4" text-anchor="end">4</text><line class="ch-grid" x1="56" y1="165.1" x2="580" y2="165.1"/><text class="ch-small" x="48" y="165.1" text-anchor="end">6</text><line class="ch-grid" x1="56" y1="128.9" x2="580" y2="128.9"/><text class="ch-small" x="48" y="128.9" text-anchor="end">8</text><line class="ch-grid" x1="56" y1="92.6" x2="580" y2="92.6"/><text class="ch-small" x="48" y="92.6" text-anchor="end">10</text><line class="ch-grid" x1="56" y1="56.3" x2="580" y2="56.3"/><text class="ch-small" x="48" y="56.3" text-anchor="end">12</text><line class="ch-grid" x1="56" y1="20" x2="580" y2="20"/><text class="ch-small" x="48" y="20" text-anchor="end">14</text><path class="ch-axis" d="M56,14 L56,274 L586,274"/><line class="ch-axis" x1="121.5" y1="274" x2="121.5" y2="279"/><text class="ch-small" x="121.5" y="292" text-anchor="middle">30</text><line class="ch-axis" x1="187" y1="274" x2="187" y2="279"/><text class="ch-small" x="187" y="292" text-anchor="middle">40</text><line class="ch-axis" x1="252.5" y1="274" x2="252.5" y2="279"/><text class="ch-small" x="252.5" y="292" text-anchor="middle">50</text><line class="ch-axis" x1="318" y1="274" x2="318" y2="279"/><text class="ch-small" x="318" y="292" text-anchor="middle">60</text><line class="ch-axis" x1="383.5" y1="274" x2="383.5" y2="279"/><text class="ch-small" x="383.5" y="292" text-anchor="middle">70</text><line class="ch-axis" x1="449" y1="274" x2="449" y2="279"/><text class="ch-small" x="449" y="292" text-anchor="middle">80</text><line class="ch-axis" x1="514.5" y1="274" x2="514.5" y2="279"/><text class="ch-small" x="514.5" y="292" text-anchor="middle">90</text><text class="dg-t-muted" x="318" y="314" text-anchor="middle">Distance (km)</text><text class="dg-t-muted" transform="translate(14,147) rotate(-90)" text-anchor="middle">Frequency</text><rect class="ch-bar" x="121.5" y="237.7" width="65.5" height="36.3"/><text class="ch-small" x="154.2" y="253.7" text-anchor="middle">2</text><rect class="ch-bar" x="187" y="201.4" width="65.5" height="72.6"/><text class="ch-small" x="219.8" y="217.4" text-anchor="middle">4</text><rect class="ch-bar" x="252.5" y="147" width="65.5" height="127"/><text class="ch-small" x="285.2" y="163" text-anchor="middle">7</text><rect class="ch-bar" x="318" y="56.3" width="65.5" height="217.7"/><text class="ch-small" x="350.8" y="72.3" text-anchor="middle">12</text><rect class="ch-bar" x="383.5" y="110.7" width="65.5" height="163.3"/><text class="ch-small" x="416.2" y="126.7" text-anchor="middle">9</text><rect class="ch-bar" x="449" y="165.1" width="65.5" height="108.9"/><text class="ch-small" x="481.8" y="181.1" text-anchor="middle">6</text><line class="ch-s4" x1="318" y1="56.3" x2="383.5" y2="110.7"/><line class="ch-s4" x1="383.5" y1="56.3" x2="318" y2="147"/><line class="ch-read" x1="358.9" y1="90.3" x2="358.9" y2="274"/><text class="ch-red" x="358.9" y="268" text-anchor="start" dx="4">Mo ≈ 66.25</text></svg><ul class="dg-legend"><li><span class="dg-swatch plain"></span>histogram</li><li><span class="dg-swatch ch-4"></span>crossing lines locate the mode</li></ul><figcaption>Mode from the histogram: join the top corners of the modal bar to the adjacent bars&#x27; corners; the crossing point drops onto Mo ≈ 66.25.</figcaption></figure>

**Median from the ogive:** draw the less-than ogive (C.F. against upper boundaries). From $\frac{N}{2} = 20$ on the y-axis, go across to the curve and then straight down. It meets the x-axis at **Me ≈ 65.8**.

<figure class="diagram"><svg style="--dg-min:420px" class="dg" viewBox="0 0 600 320" role="img" aria-labelledby="q17og-t"><title id="q17og-t">Locating the median from the ogive</title><line class="ch-grid" x1="56" y1="274" x2="580" y2="274"/><text class="ch-small" x="48" y="274" text-anchor="end">0</text><line class="ch-grid" x1="56" y1="242.2" x2="580" y2="242.2"/><text class="ch-small" x="48" y="242.2" text-anchor="end">5</text><line class="ch-grid" x1="56" y1="210.5" x2="580" y2="210.5"/><text class="ch-small" x="48" y="210.5" text-anchor="end">10</text><line class="ch-grid" x1="56" y1="178.8" x2="580" y2="178.8"/><text class="ch-small" x="48" y="178.8" text-anchor="end">15</text><line class="ch-grid" x1="56" y1="147" x2="580" y2="147"/><text class="ch-small" x="48" y="147" text-anchor="end">20</text><line class="ch-grid" x1="56" y1="115.2" x2="580" y2="115.2"/><text class="ch-small" x="48" y="115.2" text-anchor="end">25</text><line class="ch-grid" x1="56" y1="83.5" x2="580" y2="83.5"/><text class="ch-small" x="48" y="83.5" text-anchor="end">30</text><line class="ch-grid" x1="56" y1="51.8" x2="580" y2="51.8"/><text class="ch-small" x="48" y="51.8" text-anchor="end">35</text><line class="ch-grid" x1="56" y1="20" x2="580" y2="20"/><text class="ch-small" x="48" y="20" text-anchor="end">40</text><path class="ch-axis" d="M56,14 L56,274 L586,274"/><line class="ch-axis" x1="56" y1="274" x2="56" y2="279"/><text class="ch-small" x="56" y="292" text-anchor="middle">30</text><line class="ch-axis" x1="140.8" y1="274" x2="140.8" y2="279"/><text class="ch-small" x="140.8" y="292" text-anchor="middle">40</text><line class="ch-axis" x1="225.6" y1="274" x2="225.6" y2="279"/><text class="ch-small" x="225.6" y="292" text-anchor="middle">50</text><line class="ch-axis" x1="310.4" y1="274" x2="310.4" y2="279"/><text class="ch-small" x="310.4" y="292" text-anchor="middle">60</text><line class="ch-axis" x1="395.2" y1="274" x2="395.2" y2="279"/><text class="ch-small" x="395.2" y="292" text-anchor="middle">70</text><line class="ch-axis" x1="479.9" y1="274" x2="479.9" y2="279"/><text class="ch-small" x="479.9" y="292" text-anchor="middle">80</text><line class="ch-axis" x1="564.7" y1="274" x2="564.7" y2="279"/><text class="ch-small" x="564.7" y="292" text-anchor="middle">90</text><text class="dg-t-muted" x="318" y="314" text-anchor="middle">Distance (km), upper class boundaries</text><text class="dg-t-muted" transform="translate(14,147) rotate(-90)" text-anchor="middle">Cumulative frequency</text><path class="ch-s1" d="M56,274 C70.1,271.9 112.5,267.7 140.8,261.3 C169.1,255 197.3,247.5 225.6,235.9 C253.8,224.3 282.1,211.6 310.4,191.4 C338.6,171.3 366.9,137.5 395.2,115.2 C423.4,93 451.7,74 479.9,58.1 C508.2,42.2 550.6,26.3 564.7,20"/><circle class="ch-1" cx="56" cy="274" r="4"/><circle class="ch-1" cx="140.8" cy="261.3" r="4"/><text class="ch-small" x="134.8" y="251.3" text-anchor="end">2</text><circle class="ch-1" cx="225.6" cy="235.9" r="4"/><text class="ch-small" x="219.6" y="225.9" text-anchor="end">6</text><circle class="ch-1" cx="310.4" cy="191.4" r="4"/><text class="ch-small" x="304.4" y="181.4" text-anchor="end">13</text><circle class="ch-1" cx="395.2" cy="115.2" r="4"/><text class="ch-small" x="389.2" y="105.2" text-anchor="end">25</text><circle class="ch-1" cx="479.9" cy="58.1" r="4"/><text class="ch-small" x="473.9" y="48.1" text-anchor="end">34</text><circle class="ch-1" cx="564.7" cy="20" r="4"/><text class="ch-small" x="558.7" y="10" text-anchor="end">40</text><polyline class="ch-read" points="56,147 359.8,147 359.8,274"/><text class="ch-red" x="363.8" y="266">Me ≈ 65.8</text></svg><figcaption>Median from the ogive: go across from N/2 = 20 to the curve, then down to Me ≈ 65.8.</figcaption></figure>

</details>

**(iii) Nature of the distribution and a rough sketch.**

<details>
<summary>Answer</summary>

Mean (65) < median (65.83) < mode (66.25), so the distribution is **negatively skewed** (slightly skewed to the left). Most athletes ran 60–90 km, with a thinner tail towards the shorter distances.

<figure class="diagram"><svg style="--dg-min:400px" class="dg" viewBox="0 0 560 230" role="img" aria-labelledby="q17sk-t"><title id="q17sk-t">Negatively skewed curve</title><line class="ch-axis" x1="30" y1="190" x2="540" y2="190"/><polyline class="ch-s1" points="40,180.2 44,179.8 48,179.3 52,178.9 56,178.4 60,178 64,177.5 68,177 72,176.4 76,175.9 80,175.3 84,174.7 88,174.1 92,173.5 96,172.8 100,172.1 104,171.4 108,170.7 112,169.9 116,169.1 120,168.3 124,167.5 128,166.6 132,165.7 136,164.8 140,163.8 144,162.8 148,161.8 152,160.7 156,159.6 160,158.5 164,157.4 168,156.2 172,154.9 176,153.6 180,152.3 184,151 188,149.6 192,148.2 196,146.7 200,145.2 204,143.6 208,142 212,140.4 216,138.7 220,137 224,135.2 228,133.4 232,131.6 236,129.7 240,127.8 244,125.8 248,123.8 252,121.8 256,119.7 260,117.5 264,115.4 268,113.2 272,111 276,108.7 280,106.4 284,104.1 288,101.8 292,99.4 296,97.1 300,94.7 304,92.3 308,89.9 312,87.5 316,85.1 320,82.7 324,80.3 328,78 332,75.7 336,73.4 340,71.1 344,69 348,66.8 352,64.8 356,62.8 360,60.9 364,59.2 368,57.5 372,56 376,54.6 380,53.3 384,52.3 388,51.4 392,50.7 396,50.2 400,50 404,50 408,50.3 412,50.8 416,51.7 420,52.9 424,54.4 428,56.3 432,58.5 436,61.2 440,64.2 444,67.7 448,71.6 452,75.9 456,80.7 460,85.9 464,91.6 468,97.8 472,104.3 476,111.3 480,118.7 484,126.4 488,134.4 492,142.6 496,150.9 500,159.2 504,167.2 508,174.8 512,181.6 516,187.1 520,190"/><line class="ch-read" x1="330" y1="78" x2="330" y2="190"/><text class="ch-small" x="330" y="208" text-anchor="middle">Mean</text><line class="ch-read" x1="366" y1="59.2" x2="366" y2="190"/><text class="ch-small" x="366" y="208" text-anchor="middle">Median</text><line class="ch-read" x1="400" y1="50" x2="400" y2="190"/><text class="ch-small" x="400" y="208" text-anchor="middle">Mode</text><text class="dg-t-strong" x="280.0" y="22" text-anchor="middle">Negatively skewed (tail to the left)</text></svg><figcaption>Rough sketch: mean (65) &lt; median (65.83) &lt; mode (66.25), so it is slightly negatively skewed.</figcaption></figure>

</details>

## Q18. Weighted arithmetic mean

**(a) GPA: Mathematics (4 credits, 3.7), Science (3 credits, 3.3), History (2 credits, 3.0).**

<details>
<summary>Answer</summary>

The credits are the weights.

$\text{GPA} = \dfrac{\sum wx}{\sum w} = \dfrac{4(3.7) + 3(3.3) + 2(3.0)}{4 + 3 + 2} = \dfrac{14.8 + 9.9 + 6.0}{9} = \dfrac{30.7}{9} = \mathbf{3.41}$

</details>

**(b) 30 females averaged 60 and 70 males averaged 72. Find the mean for the whole class.**

<details>
<summary>Answer</summary>

$\bar{x} = \dfrac{n_1\bar{x}_1 + n_2\bar{x}_2}{n_1 + n_2} = \dfrac{30(60) + 70(72)}{30 + 70} = \dfrac{1800 + 5040}{100} = \mathbf{68.40}$

</details>

**(c) Three groups average \$150, \$170 and \$140. The first two groups have 17 and 12 people, and the combined average is \$153.25. Find the size of the third group.**

<details>
<summary>Answer</summary>

Let the third group have $n$ people.

$153.25 = \dfrac{17(150) + 12(170) + 140n}{17 + 12 + n} = \dfrac{2550 + 2040 + 140n}{29 + n}$

$153.25(29 + n) = 4590 + 140n$

$4444.25 + 153.25n = 4590 + 140n$

$13.25n = 145.75 \Rightarrow n = \mathbf{11}$ people.

</details>

## Q19. Daily sales of a retail store

Mon 1200, Tue 1500, Wed 900, Thu 1800, Fri 2100, Sat 3000, Sun 2500 (in \$)

**(a) Mean daily sales.**

<details>
<summary>Answer</summary>

$\bar{x} = \dfrac{1200 + 1500 + 900 + 1800 + 2100 + 3000 + 2500}{7} = \dfrac{13000}{7} = 1857.14$, so mean daily sales are **\$1857.14**.

</details>

**(b) Median sales.**

<details>
<summary>Answer</summary>

Ordered: 900, 1200, 1500, **1800**, 2100, 2500, 3000. With $n = 7$, the median is the $\frac{7+1}{2} = 4$th value: $M_e = 1800$, so median sales are **\$1800**.

</details>

**(c) Which measure better represents "typical" daily sales, and why?**

<details>
<summary>Answer</summary>

The **median (\$1800)** is the better measure of typical daily sales. The weekend sales, especially Saturday's **\$3000**, are much higher than the weekday sales, and they pull the **mean** upwards: \$1857.14 is higher than the sales on four of the seven days. The median depends only on the middle value, so it isn't affected by extreme values. Here the two are fairly close, so the skew is mild, but the median still describes an ordinary day more fairly.

</details>

## Q20. Choosing the right measure of central tendency

<details>
<summary>(a) Monthly incomes of 30 families, one earning far more than the others</summary>

**Median.** The one very high income is an **extreme value (outlier)** that would pull the mean far upwards. The median is not affected by extreme values, so it gives a better picture of a typical family's income.

</details>

<details>
<summary>(b) Colour choices of 25 students</summary>

**Mode.** Colour is **nominal (qualitative)** data. It can't be added or ordered, so the mean and median are meaningless. The mode (most popular colour) is the only suitable measure.

</details>

<details>
<summary>(c) Commuting times of 40 students, roughly symmetric with no extreme values</summary>

**Mean.** The data is quantitative, symmetric and has no outliers, so the mean is reliable, and it uses **every value**. (In a symmetric distribution the mean, median and mode are about equal anyway.)

</details>

<details>
<summary>(d) Modes of transport (bus, car, bicycle, walking)</summary>

**Mode.** Transport type is **nominal** data, so only the mode, the most common type, makes sense.

</details>

<details>
<summary>(e) Test scores: 45, 48, 50, 52, 55, 58, 60, 62, 65, 95</summary>

**Median.** The score **95** is an outlier.

Mean $= \dfrac{590}{10} = 59$, which is pulled up by 95. Median $= \dfrac{55 + 58}{2} = 56.5$. Nine of the ten scores are between 45 and 65, so the median (56.5) represents the class better.

</details>

<details>
<summary>(f) Books read per month: 0, 1, 1, 2, 2, 2, 3, 3, 4</summary>

All three measures are equal: mean $= \dfrac{18}{9} = 2$, median = 5th value $= 2$, mode $= 2$ (it appears three times). The data is **symmetric** with no outliers, so the **mean** is appropriate, because it uses all the values. The median or mode would give the same answer. Since the data is a whole-number count, the **mode** (2 books) is also a natural way to describe the typical student.

</details>

## Q21. Time taken by 120 children to complete a puzzle (ogive)

Values read from the ogive (estimates to the nearest unit):

| Time (s) | 0 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 | 50 |
|---|---|---|---|---|---|---|---|---|---|---|
| C.F. | 0 | 4 | 8 | 16 | 40 | 85 | 102 | 112 | 117 | 120 |

**(i) Frequency distribution table.**

<details>
<summary>Answer</summary>

Using classes of width 10 seconds:

| Time (s) | C.F. at upper end | Frequency | Midpoint $x$ | $fx$ |
|---|---|---|---|---|
| 0–10 | 4 | 4 | 5 | 20 |
| 10–20 | 16 | 16 − 4 = 12 | 15 | 180 |
| 20–30 | 85 | 85 − 16 = 69 | 25 | 1725 |
| 30–40 | 112 | 112 − 85 = 27 | 35 | 945 |
| 40–50 | 120 | 120 − 112 = 8 | 45 | 360 |
| **Total** | | **N = 120** | | **3230** |

(Readings from a graph are estimates, so your frequencies may differ by one or two. The method is what earns the marks.)

</details>

**(ii) Mean, median and mode.**

<details>
<summary>Answer</summary>

**Mean:** $\bar{x} = \dfrac{\sum fx}{N} = \dfrac{3230}{120} = \mathbf{26.92}$ seconds.

**Median:** $\frac{N}{2} = 60$, so the median class is **20–30** ($L = 20$, $F = 16$, $f = 69$, $h = 10$).
$M_e = 20 + \dfrac{60 - 16}{69} \times 10 = 20 + 6.38 = \mathbf{26.38}$ seconds

**Mode:** the modal class is **20–30** ($f_1 = 69$, $f_0 = 12$, $f_2 = 27$).
$\Delta_1 = 69 - 12 = 57$, $\Delta_2 = 69 - 27 = 42$
$M_o = 20 + \dfrac{57}{57 + 42} \times 10 = 20 + 5.76 = \mathbf{25.76}$ seconds

</details>

**(iii) How many children took between 15 and 30 seconds?**

<details>
<summary>Answer</summary>

C.F. at 30 s − C.F. at 15 s $\approx 85 - 8 = \mathbf{77}$ children.

</details>

**(iv) Percentage of children who took between 15 and 30 seconds.**

<details>
<summary>Answer</summary>

$\dfrac{77}{120} \times 100\% = \mathbf{64.17\%}$

</details>

**(v) Median and quartiles from the graph.**

<details>
<summary>Answer</summary>

Find the positions on the C.F. axis, go across to the curve, then down to the time axis:

$Q_1$: $\frac{N}{4} = 30$th child → $Q_1 \approx \mathbf{23.7}$ s

$Q_2$ (median): $\frac{N}{2} = 60$th child → $M_e = Q_2 \approx \mathbf{26.3}$ s

$Q_3$: $\frac{3N}{4} = 90$th child → $Q_3 \approx \mathbf{31.1}$ s

<figure class="diagram"><svg style="--dg-min:420px" class="dg" viewBox="0 0 600 320" role="img" aria-labelledby="q21og-t"><title id="q21og-t">Reading quartiles from the ogive</title><line class="ch-grid" x1="56" y1="274" x2="580" y2="274"/><text class="ch-small" x="48" y="274" text-anchor="end">0</text><line class="ch-grid" x1="56" y1="231.7" x2="580" y2="231.7"/><text class="ch-small" x="48" y="231.7" text-anchor="end">20</text><line class="ch-grid" x1="56" y1="189.3" x2="580" y2="189.3"/><text class="ch-small" x="48" y="189.3" text-anchor="end">40</text><line class="ch-grid" x1="56" y1="147" x2="580" y2="147"/><text class="ch-small" x="48" y="147" text-anchor="end">60</text><line class="ch-grid" x1="56" y1="104.7" x2="580" y2="104.7"/><text class="ch-small" x="48" y="104.7" text-anchor="end">80</text><line class="ch-grid" x1="56" y1="62.3" x2="580" y2="62.3"/><text class="ch-small" x="48" y="62.3" text-anchor="end">100</text><line class="ch-grid" x1="56" y1="20" x2="580" y2="20"/><text class="ch-small" x="48" y="20" text-anchor="end">120</text><path class="ch-axis" d="M56,14 L56,274 L586,274"/><line class="ch-axis" x1="56" y1="274" x2="56" y2="279"/><text class="ch-small" x="56" y="292" text-anchor="middle">0</text><line class="ch-axis" x1="157.7" y1="274" x2="157.7" y2="279"/><text class="ch-small" x="157.7" y="292" text-anchor="middle">10</text><line class="ch-axis" x1="259.5" y1="274" x2="259.5" y2="279"/><text class="ch-small" x="259.5" y="292" text-anchor="middle">20</text><line class="ch-axis" x1="361.2" y1="274" x2="361.2" y2="279"/><text class="ch-small" x="361.2" y="292" text-anchor="middle">30</text><line class="ch-axis" x1="463" y1="274" x2="463" y2="279"/><text class="ch-small" x="463" y="292" text-anchor="middle">40</text><line class="ch-axis" x1="564.7" y1="274" x2="564.7" y2="279"/><text class="ch-small" x="564.7" y="292" text-anchor="middle">50</text><text class="dg-t-muted" x="318" y="314" text-anchor="middle">Time (seconds)</text><text class="dg-t-muted" transform="translate(14,147) rotate(-90)" text-anchor="middle">Cumulative frequency</text><path class="ch-s1" d="M56,274 C73,272.6 132.3,268.4 157.7,265.5 C183.2,262.7 191.7,261.3 208.6,257.1 C225.6,252.8 242.5,251.4 259.5,240.1 C276.5,228.8 293.4,213.7 310.4,189.3 C327.3,165 344.3,116 361.2,94.1 C378.2,72.2 395.2,67.6 412.1,58.1 C429.1,48.6 446,42.2 463,36.9 C479.9,31.6 496.9,29.2 513.9,26.3 C530.8,23.5 556.3,21.1 564.7,20"/><circle class="ch-1" cx="56" cy="274" r="4"/><circle class="ch-1" cx="157.7" cy="265.5" r="4"/><text class="ch-small" x="151.7" y="255.5" text-anchor="end">4</text><circle class="ch-1" cx="208.6" cy="257.1" r="4"/><text class="ch-small" x="202.6" y="247.1" text-anchor="end">8</text><circle class="ch-1" cx="259.5" cy="240.1" r="4"/><text class="ch-small" x="253.5" y="230.1" text-anchor="end">16</text><circle class="ch-1" cx="310.4" cy="189.3" r="4"/><text class="ch-small" x="304.4" y="179.3" text-anchor="end">40</text><circle class="ch-1" cx="361.2" cy="94.1" r="4"/><text class="ch-small" x="355.2" y="84.1" text-anchor="end">85</text><circle class="ch-1" cx="412.1" cy="58.1" r="4"/><text class="ch-small" x="406.1" y="48.1" text-anchor="end">102</text><circle class="ch-1" cx="463" cy="36.9" r="4"/><text class="ch-small" x="457" y="26.9" text-anchor="end">112</text><circle class="ch-1" cx="513.9" cy="26.3" r="4"/><text class="ch-small" x="507.9" y="16.3" text-anchor="end">117</text><circle class="ch-1" cx="564.7" cy="20" r="4"/><text class="ch-small" x="558.7" y="10" text-anchor="end">120</text><polyline class="ch-read" points="56,210.5 297.1,210.5 297.1,274"/><text class="ch-red" x="301.1" y="266">Q1</text><polyline class="ch-read" points="56,147 323.6,147 323.6,274"/><text class="ch-red" x="327.6" y="266">Q2</text><polyline class="ch-read" points="56,83.5 372.4,83.5 372.4,274"/><text class="ch-red" x="376.4" y="266">Q3</text></svg><figcaption>Redrawn from the question&#x27;s graph. Read across from CF = 30 (Q1), 60 (Q2) and 90 (Q3), then down to the time axis.</figcaption></figure>

The graph median (≈ 26.3 s) agrees with the formula median (26.38 s).

</details>

**(vi) Interquartile range.**

<details>
<summary>Answer</summary>

$\text{IQR} = Q_3 - Q_1 \approx 31.1 - 23.7 = \mathbf{7.4}$ seconds. The middle 50% of the children took between about 23.7 and 31.1 seconds.

</details>

**(vii) Nature of the data and a rough sketch.**

<details>
<summary>Answer</summary>

Mean (26.92) > median (26.38) > mode (25.76), so the distribution is **positively skewed** (slightly skewed to the right). Most children finished in 20–30 seconds, with a longer tail of slower children up to 50 seconds. The quartiles agree: $Q_3 - Q_2 = 4.8$ is larger than $Q_2 - Q_1 = 2.6$.

<figure class="diagram"><svg style="--dg-min:400px" class="dg" viewBox="0 0 560 230" role="img" aria-labelledby="q21sk-t"><title id="q21sk-t">Positively skewed curve</title><line class="ch-axis" x1="30" y1="190" x2="540" y2="190"/><polyline class="ch-s1" points="40,190 44,187.1 48,181.6 52,174.8 56,167.2 60,159.2 64,150.9 68,142.6 72,134.4 76,126.4 80,118.7 84,111.3 88,104.3 92,97.8 96,91.6 100,85.9 104,80.7 108,75.9 112,71.6 116,67.7 120,64.2 124,61.2 128,58.5 132,56.3 136,54.4 140,52.9 144,51.7 148,50.8 152,50.3 156,50 160,50 164,50.2 168,50.7 172,51.4 176,52.3 180,53.3 184,54.6 188,56 192,57.5 196,59.2 200,60.9 204,62.8 208,64.8 212,66.8 216,69 220,71.1 224,73.4 228,75.7 232,78 236,80.3 240,82.7 244,85.1 248,87.5 252,89.9 256,92.3 260,94.7 264,97.1 268,99.4 272,101.8 276,104.1 280,106.4 284,108.7 288,111 292,113.2 296,115.4 300,117.5 304,119.7 308,121.8 312,123.8 316,125.8 320,127.8 324,129.7 328,131.6 332,133.4 336,135.2 340,137 344,138.7 348,140.4 352,142 356,143.6 360,145.2 364,146.7 368,148.2 372,149.6 376,151 380,152.3 384,153.6 388,154.9 392,156.2 396,157.4 400,158.5 404,159.6 408,160.7 412,161.8 416,162.8 420,163.8 424,164.8 428,165.7 432,166.6 436,167.5 440,168.3 444,169.1 448,169.9 452,170.7 456,171.4 460,172.1 464,172.8 468,173.5 472,174.1 476,174.7 480,175.3 484,175.9 488,176.4 492,177 496,177.5 500,178 504,178.4 508,178.9 512,179.3 516,179.8 520,180.2"/><line class="ch-read" x1="160" y1="50" x2="160" y2="190"/><text class="ch-small" x="160" y="208" text-anchor="middle">Mode</text><line class="ch-read" x1="194" y1="57.5" x2="194" y2="190"/><text class="ch-small" x="194" y="208" text-anchor="middle">Median</text><line class="ch-read" x1="230" y1="75.7" x2="230" y2="190"/><text class="ch-small" x="230" y="208" text-anchor="middle">Mean</text><text class="dg-t-strong" x="280.0" y="22" text-anchor="middle">Positively skewed (tail to the right)</text></svg><figcaption>Rough sketch: mean (26.92) &gt; median (26.38) &gt; mode (25.76), so it is positively skewed.</figcaption></figure>

</details>

## Q22. Nature of a distribution from its measures

Mean = 30.8, Median = 31.35, Mode = 32.7

<details>
<summary>Answer</summary>

Here **mean (30.8) < median (31.35) < mode (32.7)**, so the distribution is **negatively skewed** (skewed to the left). The tail stretches towards the smaller values, pulling the mean below the median and mode.

A quick check with the empirical relation $\text{Mean} - \text{Mode} \approx 3(\text{Mean} - \text{Median})$: $30.8 - 32.7 = -1.9$ and $3(30.8 - 31.35) = -1.65$. Both are negative, so the result is consistent.

<figure class="diagram"><svg style="--dg-min:400px" class="dg" viewBox="0 0 560 230" role="img" aria-labelledby="q22sk-t"><title id="q22sk-t">Negatively skewed curve</title><line class="ch-axis" x1="30" y1="190" x2="540" y2="190"/><polyline class="ch-s1" points="40,180.2 44,179.8 48,179.3 52,178.9 56,178.4 60,178 64,177.5 68,177 72,176.4 76,175.9 80,175.3 84,174.7 88,174.1 92,173.5 96,172.8 100,172.1 104,171.4 108,170.7 112,169.9 116,169.1 120,168.3 124,167.5 128,166.6 132,165.7 136,164.8 140,163.8 144,162.8 148,161.8 152,160.7 156,159.6 160,158.5 164,157.4 168,156.2 172,154.9 176,153.6 180,152.3 184,151 188,149.6 192,148.2 196,146.7 200,145.2 204,143.6 208,142 212,140.4 216,138.7 220,137 224,135.2 228,133.4 232,131.6 236,129.7 240,127.8 244,125.8 248,123.8 252,121.8 256,119.7 260,117.5 264,115.4 268,113.2 272,111 276,108.7 280,106.4 284,104.1 288,101.8 292,99.4 296,97.1 300,94.7 304,92.3 308,89.9 312,87.5 316,85.1 320,82.7 324,80.3 328,78 332,75.7 336,73.4 340,71.1 344,69 348,66.8 352,64.8 356,62.8 360,60.9 364,59.2 368,57.5 372,56 376,54.6 380,53.3 384,52.3 388,51.4 392,50.7 396,50.2 400,50 404,50 408,50.3 412,50.8 416,51.7 420,52.9 424,54.4 428,56.3 432,58.5 436,61.2 440,64.2 444,67.7 448,71.6 452,75.9 456,80.7 460,85.9 464,91.6 468,97.8 472,104.3 476,111.3 480,118.7 484,126.4 488,134.4 492,142.6 496,150.9 500,159.2 504,167.2 508,174.8 512,181.6 516,187.1 520,190"/><line class="ch-read" x1="330" y1="78" x2="330" y2="190"/><text class="ch-small" x="330" y="208" text-anchor="middle">Mean</text><line class="ch-read" x1="366" y1="59.2" x2="366" y2="190"/><text class="ch-small" x="366" y="208" text-anchor="middle">Median</text><line class="ch-read" x1="400" y1="50" x2="400" y2="190"/><text class="ch-small" x="400" y="208" text-anchor="middle">Mode</text><text class="dg-t-strong" x="280.0" y="22" text-anchor="middle">Negatively skewed (tail to the left)</text></svg><figcaption>Mean (30.8) &lt; median (31.35) &lt; mode (32.7): negatively skewed.</figcaption></figure>

| Shape | Order of the measures |
|---|---|
| Symmetric | Mean = Median = Mode |
| Positively skewed (tail right) | Mode < Median < Mean |
| Negatively skewed (tail left) | Mean < Median < Mode |

</details>
