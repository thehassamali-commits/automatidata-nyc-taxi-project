# Automatidata: Predicting Fare Amount — Multiple Linear Regression

**Google Advanced Data Analytics Certificate — Course 4: Regression Analysis**
**End-of-Course Project**

## Project overview

Continuing the Automatidata (NYC TLC) engagement, this stage builds a model that predicts a
taxi ride's **fare amount before the ride happens** — using only information that would
realistically be available at booking time, not information only known after a trip is complete
(like exact distance traveled or trip duration).

## Business task

> Can we build a regression model that accurately predicts a rider's fare, using only features
> available before the ride starts, so the business can show riders an estimated price upfront?

## Data

- **Source:** `2017_Yellow_Taxi_Trip_Data.csv` — the same NYC TLC dataset used throughout this
  project
- **Size:** 22,699 rows × 18 columns, no missing values, no duplicate rows

## Method

1. **Feature engineering** — derived `mean_distance` and `mean_duration` per pickup/dropoff zone
   pair (historical averages), and a binary `rush_hour` flag, since exact trip distance and
   duration aren't known before a ride starts and can't be used as predictive features without
   causing data leakage.
2. **Outlier treatment** — negative fares and durations imputed to 0; upper-bound outliers capped
   using the Q3 + 6×IQR rule.
3. **Model** — Multiple Linear Regression, trained on an 80/20 train/test split with standardized
   features.

**Final feature set:** `VendorID`, `passenger_count`, `mean_distance`, `mean_duration`,
`rush_hour` → predicting `fare_amount`

## Results

| Metric | Training set | Test set |
|---|---|---|
| **R²** | 0.840 | **0.868** |
| MAE | $2.19 | $2.13 |
| RMSE | $4.23 | $3.79 |

The model explains about **87% of the variance** in fare amount using only pre-ride-available
features, with an average prediction error of roughly **$2.13**. Performance on the test set
being slightly *better* than training (rather than worse) suggests the model generalizes well
and isn't overfitting.

## Key business insight

`mean_duration` was by far the strongest predictor of fare amount — far more influential than
passenger count or vendor. This makes sense operationally: time-based costs (traffic, wait time)
dominate NYC taxi pricing more than raw distance alone.

**Recommendation:** This model is accurate enough to power an upfront fare estimate feature in a
rider-facing app, using only route history and time-of-day — no live GPS trip data required.

## Repository structure

```
03-regression-analysis/
├── README.md
├── 2017_Yellow_Taxi_Trip_Data.csv
├── regression_modeling.ipynb        # feature engineering, model training, evaluation
└── reports/
    ├── Course4_PACE_Strategy_Document.docx
    └── Course4_Executive_Summary.pptx
```

## Tools used

- Python — `pandas`, `numpy`, `scikit-learn` (`LinearRegression`, `StandardScaler`)
- Jupyter Notebook

## Author

Hassam Ali — [github.com/thehassamali-commits](https://github.com/thehassamali-commits)
Part of the Google Advanced Data Analytics Certificate coursework.
