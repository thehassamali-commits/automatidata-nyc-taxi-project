# Automatidata: NYC Taxi Data — End-to-End Analytics Project

**Google Advanced Data Analytics Certificate — Courses 2 through 5**

A complete, four-stage data analytics project built around a single running business scenario:
**Automatidata**, a data consulting firm helping the **New York City Taxi & Limousine Commission
(TLC)** turn raw trip data into decisions. Each stage builds directly on the work and findings of
the one before it — same dataset, same business relationship, increasing analytical depth.

## The story, stage by stage

| Stage | Question answered | Method | Key result |
|---|---|---|---|
| [**01 · EDA**](./01-eda) | What does the data actually look like, and what's worth investigating further? | Data cleaning, descriptive statistics, exploratory visualization | Identified fare/tip patterns and data-quality issues (negative fares, extreme outliers) worth flagging before any modeling |
| [**02 · Hypothesis Testing**](./02-hypothesis-testing) | Is the fare difference between credit card and cash payments real, or just noise? | Two-sample (Welch's) t-test, α = 0.05 | Statistically significant difference confirmed (p ≈ 6.8×10⁻¹²) — credit card fares average $1.22 higher |
| [**03 · Regression Analysis**](./03-regression-analysis) | Can we predict a rider's fare *before* the ride happens? | Multiple linear regression on pre-ride-available features | R² = 0.868 on test data — explains ~87% of fare variance using only route history and time of day |
| [**04 · Machine Learning**](./04-machine-learning) | Can we predict which riders are likely to tip generously? | Random Forest & XGBoost classification, GridSearchCV-tuned | XGBoost: F1 = 0.753, accuracy = 0.712 on test data |

## Why this structure

Most portfolio EDA projects stop at charts. This project instead follows the same dataset through
a realistic analytics lifecycle: **explore → validate a hypothesis statistically → build a
predictive model → build a classification model** — each stage handing its engineered features
forward to the next (e.g., the distance/duration predictions from Stage 3 become input features
for Stage 4). Every stage includes its own PACE strategy document and executive summary, matching
how the analysis would actually be communicated to a non-technical stakeholder at each checkpoint.

## Repository structure

```
automatidata-nyc-taxi-project/
├── README.md                      # you are here
├── 01-eda/                        # exploratory data analysis
├── 02-hypothesis-testing/         # statistical A/B test
├── 03-regression-analysis/        # fare prediction (regression)
└── 04-machine-learning/           # generous-tipper prediction (classification)
```

Each stage folder is self-contained and runnable on its own — includes its own copy of the
dataset, notebook, and stakeholder-facing reports (PACE strategy document + executive summary).

## Dataset

`2017_Yellow_Taxi_Trip_Data.csv` — provided by NYC TLC for this coursework. 22,699 rows, one row
per taxi trip. Created for pedagogical purposes; not necessarily representative of real-world NYC
taxi rider behavior at scale.

## Tools used across the project

Python (`pandas`, `numpy`, `scikit-learn`, `xgboost`, `scipy.stats`), Jupyter Notebook,
Matplotlib/Seaborn for visualization.

## Author

Hassam Ali — [github.com/thehassamali-commits](https://github.com/thehassamali-commits)
Built as part of the Google Advanced Data Analytics Certificate.
