# 🚕 NYC Yellow Taxi 2017 — Exploratory Data Analysis

**An end-to-end EDA project on 22,699 New York City yellow taxi trips, uncovering ridership patterns, fare behavior, and tipping trends to support data-driven decisions for taxi operators and city planners.**

[![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![pandas](https://img.shields.io/badge/pandas-1.5-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📌 Why this project exists

New York City's Taxi & Limousine Commission collects a detailed record of every yellow cab trip in the city. On its own, that data is just rows and columns — pickup times, distances, fares. The goal of this project is to turn that raw log into a **clear story about how, when, and why people ride NYC taxis**, and to package the findings so that *anyone* — whether they read code or not — can act on them.

This repository contains the full analysis, from raw CSV to polished findings, and is written for **two different readers**:

| If you are... | Start here |
|---|---|
| 🧑‍💼 A manager, stakeholder, or recruiter who wants the **headline findings** in plain English | 📄 [`EXECUTIVE_SUMMARY.md`](EXECUTIVE_SUMMARY.md) |
| 🧑‍💻 An analyst, data scientist, or engineer who wants the **methodology, statistics, and code** | 📄 [`TECHNICAL_REPORT.md`](TECHNICAL_REPORT.md) |
| 🎤 Someone who wants a **slide-deck version** to skim or present | 📊 [`presentation.pptx`](presentation.pptx) |
| 🔬 Someone who wants to **run the analysis themselves** | 📓 [`EDA_on_dataset.ipynb`](EDA_on_dataset.ipynb) |

---

## 🗺️ The story, in one paragraph

A 2017 sample of NYC yellow cab trips was cleaned and explored to test some basic assumptions about taxi ridership — do longer trips cost more, do passengers tip predictably, and when is the city busiest? The data confirmed a **strong relationship between distance and fare** (r ≈ 0.77), found that the **average tip is roughly 11% of the fare** but that **over a third of riders leave no tip at all**, identified **outliers in fare and distance worth flagging operationally** (e.g. a $1,200 trip and a -$120 fare), and surfaced clear **weekly and seasonal demand patterns** that can inform driver scheduling and pricing.

---

## 📊 Key findings at a glance

<table>
<tr>
<td width="33%" align="center">

### 🧍 71%
of trips carry a **single passenger** — the overwhelming default ride type

</td>
<td width="33%" align="center">

### 💵 0.77
correlation between **trip distance and total fare** — distance is the strongest single driver of price

</td>
<td width="33%" align="center">

### 🤷 35%
of trips end with **zero tip** — tipping is far from guaranteed

</td>
</tr>
</table>

| Visual | What it shows |
|---|---|
| ![Distance vs Fare](images/14_distance_vs_amount.png) | Trip distance is the clearest predictor of total fare — but fare still varies a lot at any given distance, hinting at flat-rate trips, tolls, and surcharges. |
| ![Rides by Day](images/11_rides_by_day.png) | Ridership climbs steadily from Monday and peaks on **Friday**, before dropping off over the weekend. |
| ![Revenue by Month](images/13_revenue_by_month.png) | Revenue is noticeably softer in **July–September** (summer slowdown) and stronger in spring and October. |

*(Full chart gallery and interpretation: see the [Technical Report](TECHNICAL_REPORT.md#visual-findings) or the [slide deck](presentation.pptx).)*

---

## 🧰 Tech stack & approach

- **Language:** Python 3
- **Core libraries:** `pandas`, `numpy`, `matplotlib`, `seaborn` (see [`requirements.txt`](requirements.txt))
- **Process:** Followed the **PACE framework** (Plan → Analyze → Construct → Execute) — a structured approach to exploratory data analysis that pairs each stage with a clear deliverable.
- **Workflow:** Load → inspect → clean (dates, missing values, duplicates) → engineer features (`duration`, `month`, `day`) → univariate analysis (box plots & histograms) → bivariate analysis (group comparisons, correlation, scatter plots) → translate findings into recommendations.

```
data/                          Raw dataset (CSV)
EDA_on_dataset.ipynb           Full analysis notebook (code + outputs)
analysis.py                    Standalone script that regenerates every chart in images/
images/                        15 exported chart PNGs used across the report & slides
EXECUTIVE_SUMMARY.md           Plain-language summary for non-technical readers
TECHNICAL_REPORT.md            Full technical write-up: methodology, stats, limitations
presentation.pptx              Slide deck telling the same story visually
requirements.txt               Python dependencies
```

---

## ▶️ Reproduce this analysis

```bash
git clone https://github.com/thehassamali-commits/<this-repo>.git
cd <this-repo>
pip install -r requirements.txt
jupyter notebook EDA_on_dataset.ipynb
# — or, to regenerate every chart in images/ as plain PNGs —
python analysis.py
```

---

## 📂 Dataset

2017 NYC Yellow Taxi trip records (a 22,699-trip sample), containing pickup/drop-off timestamps and locations, trip distance, passenger count, payment type, and the full fare breakdown (base fare, tolls, tax, tip, total). Each row is one completed taxi trip.

---

## 👤 About

Built by **Hassam Ali** as part of an ongoing data analytics learning journey. More projects and write-ups: see my [portfolio site](https://thehassamali-commits.github.io/portfolio/).

## 📄 License

This project is licensed under the [MIT License](LICENSE).
