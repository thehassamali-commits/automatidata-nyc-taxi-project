# Automatidata: Fare Amount & Payment Type — A/B Hypothesis Test

**Google Advanced Data Analytics Certificate — Course 3: The Power of Statistics**
**End-of-Course Project**

## Project overview

Automatidata is a data consulting firm working with the **New York City Taxi & Limousine
Commission (TLC)** to help turn their trip data into actionable business insight. TLC asked
Automatidata to investigate whether **payment type** (credit card vs. cash) is related to
**fare amount**, as part of a broader effort to identify strategies for increasing driver
revenue.

This project conducts an **A/B test** — implemented as a two-sample hypothesis test — to
determine whether the observed difference in average fare amount between credit card and cash
payments is statistically significant, or simply due to random sampling variation.

## Business task

> Is there a statistically significant difference in average fare amount between customers who
> pay by credit card and customers who pay by cash?

## Data

- **Source:** `2017_Yellow_Taxi_Trip_Data.csv` — provided by NYC TLC for this project
- **Size:** 22,699 rows × 17 columns, each row representing one taxi trip
- **Note:** This dataset was created for pedagogical purposes and may not be indicative of real
  New York City taxi rider behavior.

Key columns used in this analysis:

| Column | Description |
|---|---|
| `payment_type` | 1 = Credit card, 2 = Cash, 3 = No charge, 4 = Dispute, 5 = Unknown |
| `fare_amount` | The time-and-distance fare calculated by the meter |

## Method

1. **Exploratory Data Analysis** — descriptive statistics (`.describe()`, `.value_counts()`,
   `groupby().mean()`) to understand data quality, group sizes, and initial average fare
   differences by payment type.
2. **Hypothesis test** — an independent two-sample **t-test (Welch's t-test)** comparing mean
   `fare_amount` between the credit card and cash groups, at a significance level of **α = 0.05**.

**Hypotheses:**
- **H₀:** There is no difference in the average fare amount between customers who use credit
  cards and customers who use cash.
- **Hₐ:** There is a difference in the average fare amount between customers who use credit
  cards and customers who use cash.

## Results

| Metric | Credit card | Cash |
|---|---|---|
| Mean fare amount | \$13.43 | \$12.21 |
| Sample size | 15,265 | 7,267 |

**Test statistic:** t = 6.87  •  **p-value:** ≈ 6.80 × 10⁻¹²  •  **df ≈** 16,675

Since p < 0.05, we **reject the null hypothesis**. There is a statistically significant
difference in average fare amount between credit card and cash payments, with credit card fares
being higher on average.

## Key business insight

Credit card payments are associated with statistically significantly higher average fares than
cash payments. This is a **correlation, not proof of causation** — it likely reflects that
credit cards are more commonly used for longer or higher-value trips (e.g., airport runs), while
cash is more common for short, local trips.

**Recommendation:** Before pursuing any policy change, investigate whether trip distance or trip
type is driving the fare difference. If the link holds after controlling for distance, TLC could
explore incentives that encourage credit card adoption on longer or pre-booked trips as a lever
to help increase driver revenue.

## Important caveat on realism

This project treats the dataset as though riders were randomly assigned to a "must pay credit
card" or "must pay cash" group, which is what a true A/B test requires. In reality, riders
self-selected their own payment method — so while the statistical result is valid, it should be
interpreted as an **association**, not a proven causal effect of payment type on fare amount.

## Repository structure

```
Automatidata-Hypothesis-Testing/
├── README.md
├── data/
│   └── 2017_Yellow_Taxi_Trip_Data.csv
├── notebooks/
│   └── Automatidata_Hypothesis_Testing.ipynb   # EDA + two-sample t-test, with outputs
└── reports/
    ├── Course3_PACE_Strategy_Document.docx     # PACE framework reflections
    └── Course3_Executive_Summary.pptx          # One-page executive summary for stakeholders
```

## Tools used

- Python — `pandas`, `numpy`, `scipy.stats`
- Jupyter Notebook
- Statistical method: independent two-sample t-test (Welch's t-test)

## Author

Hassam Ali — [github.com/thehassamali-commits](https://github.com/thehassamali-commits)
Part of the Google Advanced Data Analytics Certificate coursework.
