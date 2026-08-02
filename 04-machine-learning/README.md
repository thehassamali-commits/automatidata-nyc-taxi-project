# Automatidata: Predicting Generous Tippers — Classification Models

**Google Advanced Data Analytics Certificate — Course 5: Machine Learning Basics**
**End-of-Course Project**

## Project overview

The final modeling stage of the Automatidata engagement. Rather than predicting a continuous
value (fare amount, from Course 4), this stage tackles a **classification problem**: predicting
whether a rider is likely to be a "generous" tipper (tip ≥ 20%), using only information available
before or during the ride — never the tip amount itself.

## Business task

> Can we predict, before a ride ends, whether a passenger is likely to leave a generous tip? A
> reliable signal here could help the business target in-app prompts or driver incentives more
> effectively.

## Data

- **Source:** the same NYC TLC taxi dataset, merged with the `mean_distance` / `mean_duration`
  predictions engineered in the Course 4 regression stage (`nyc_preds_means.csv`)
- **Scope:** limited to credit card payments only — cash tips aren't recorded in this dataset, so
  including them would falsely appear as "never generous"

## Method

1. **Target creation** — `generous` = 1 if `tip_amount / fare_amount ≥ 0.20`, else 0
2. **Feature engineering** — time-based features (`am_rush`, `daytime`, `pm_rush`, `night`,
   day of week, month) derived from pickup timestamp, combined with the distance/duration
   estimates from the regression stage
3. **Models compared** — Random Forest and XGBoost, both tuned via `GridSearchCV` (3-fold
   cross-validation, optimizing for F1 score)

## Results

| Model | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|
| Random Forest (test) | 0.685 | 0.821 | 0.747 | 0.707 |
| **XGBoost (test)** | **0.688** | **0.831** | **0.753** | **0.712** |

XGBoost was the stronger model on every metric, though only marginally ahead of Random Forest —
both meaningfully outperform a random guess (50% accuracy on a roughly balanced target).

## Key business insight

The model correctly identifies generous tippers about 83% of the time it predicts "generous"
(recall), meaning it's better used as a **broad targeting signal** (e.g., which ride types
correlate with generous tipping) than as a precise per-rider prediction tool — the precision
(~69%) means roughly 3 in 10 flagged riders won't actually tip generously.

**Recommendation:** Use the model's feature importances (time of day and ride-pattern features
ranked highest) to inform driver-facing guidance on which shifts/routes trend toward better tips,
rather than using it for individual per-passenger targeting.

## Repository structure

```
04-machine-learning/
├── README.md
├── 2017_Yellow_Taxi_Trip_Data.csv
├── nyc_preds_means.csv               # distance/duration predictions carried over from Course 4
├── machine_learning_model.ipynb      # feature engineering, model training, evaluation
└── reports/
    ├── Course5_PACE_Strategy_Document.docx
    └── Course5_Executive_Summary.pptx
```

## Tools used

- Python — `pandas`, `numpy`, `scikit-learn`, `xgboost`
- Jupyter Notebook
- `GridSearchCV` for hyperparameter tuning

## Author

Hassam Ali — [github.com/thehassamali-commits](https://github.com/thehassamali-commits)
Part of the Google Advanced Data Analytics Certificate coursework.
