"""
NYC 2017 Yellow Taxi Trip Data - EDA chart generation & summary stats.
Reproduces the analysis from EDA_on_dataset.ipynb with a consistent,
professional visual style and writes out PNGs + a stats JSON used to
build the executive summary, technical report, and slide deck.
"""
import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

# ---------------------------------------------------------------
# Style
# ---------------------------------------------------------------
PRIMARY = "#F2B705"     # taxi yellow
DARK = "#1E2761"        # navy
ACCENT = "#0D9488"      # teal
GRAY = "#64748B"

sns.set_theme(style="whitegrid", rc={
    "axes.edgecolor": "#D8DCE2",
    "axes.facecolor": "white",
    "figure.facecolor": "white",
    "grid.color": "#EDEFF2",
    "axes.titleweight": "bold",
    "axes.titlesize": 14,
    "axes.labelsize": 11,
    "font.family": "DejaVu Sans",
})
plt.rcParams["savefig.dpi"] = 160

OUT = "images"

def savefig(name):
    plt.tight_layout()
    plt.savefig(f"{OUT}/{name}.png", bbox_inches="tight")
    plt.close()

# ---------------------------------------------------------------
# Load & clean (mirrors notebook)
# ---------------------------------------------------------------
df = pd.read_csv("data/2017_Yellow_Taxi_Trip_Data.csv")
df["tpep_pickup_datetime"] = pd.to_datetime(df["tpep_pickup_datetime"])
df["tpep_dropoff_datetime"] = pd.to_datetime(df["tpep_dropoff_datetime"])
df["duration"] = (df["tpep_dropoff_datetime"] - df["tpep_pickup_datetime"]).dt.total_seconds() / 60
df["month"] = df["tpep_pickup_datetime"].dt.month_name()
df["day"] = df["tpep_pickup_datetime"].dt.day_name()

n_rows, n_cols = df.shape
stats = {}
stats["n_rows"] = int(n_rows)
stats["n_cols"] = int(n_cols)
stats["date_min"] = str(df["tpep_pickup_datetime"].min())
stats["date_max"] = str(df["tpep_pickup_datetime"].max())
stats["missing_values_total"] = int(df.isna().sum().sum())
stats["duplicate_rows"] = int(df.duplicated().sum())

# ---------------------------------------------------------------
# 1. Trip distance
# ---------------------------------------------------------------
plt.figure(figsize=(9, 5))
sns.boxplot(x=df["trip_distance"], color=PRIMARY)
plt.title("Trip Distance — Box Plot")
plt.xlabel("Trip Distance (miles)")
savefig("01_trip_distance_box")

plt.figure(figsize=(9, 5))
sns.histplot(df["trip_distance"], bins=50, kde=True, color=PRIMARY, edgecolor="white")
plt.title("Trip Distance — Distribution")
plt.xlabel("Trip Distance (miles)")
plt.ylabel("Number of Trips")
savefig("02_trip_distance_hist")

stats["trip_distance_mean"] = float(df["trip_distance"].mean())
stats["trip_distance_median"] = float(df["trip_distance"].median())
stats["trip_distance_max"] = float(df["trip_distance"].max())
stats["trip_distance_p95"] = float(df["trip_distance"].quantile(0.95))
q1, q3 = df["trip_distance"].quantile([0.25, 0.75])
iqr = q3 - q1
upper_fence = q3 + 1.5 * iqr
stats["trip_distance_outliers_pct"] = float((df["trip_distance"] > upper_fence).mean() * 100)

# ---------------------------------------------------------------
# 2. Total amount
# ---------------------------------------------------------------
plt.figure(figsize=(9, 5))
sns.boxplot(x=df["total_amount"], color=ACCENT)
plt.title("Total Fare Amount — Box Plot")
plt.xlabel("Total Amount ($)")
savefig("03_total_amount_box")

plt.figure(figsize=(9, 5))
sns.histplot(df["total_amount"], bins=50, kde=True, color=ACCENT, edgecolor="white")
plt.title("Total Fare Amount — Distribution")
plt.xlabel("Total Amount ($)")
plt.ylabel("Number of Trips")
savefig("04_total_amount_hist")

stats["total_amount_mean"] = float(df["total_amount"].mean())
stats["total_amount_median"] = float(df["total_amount"].median())
stats["total_amount_min"] = float(df["total_amount"].min())
stats["total_amount_max"] = float(df["total_amount"].max())
stats["negative_total_amount_rows"] = int((df["total_amount"] < 0).sum())

# ---------------------------------------------------------------
# 3. Tip amount
# ---------------------------------------------------------------
plt.figure(figsize=(9, 5))
sns.boxplot(x=df["tip_amount"], color=DARK)
plt.title("Tip Amount — Box Plot")
plt.xlabel("Tip Amount ($)")
savefig("05_tip_amount_box")

plt.figure(figsize=(9, 5))
sns.histplot(df["tip_amount"], bins=50, kde=True, color=DARK, edgecolor="white")
plt.title("Tip Amount — Distribution")
plt.xlabel("Tip Amount ($)")
plt.ylabel("Number of Trips")
savefig("06_tip_amount_hist")

plt.figure(figsize=(9, 5))
sns.histplot(data=df, x="tip_amount", hue="VendorID", bins=50, multiple="layer",
             palette=[PRIMARY, DARK])
plt.title("Tip Amount Distribution by Vendor")
plt.xlabel("Tip Amount ($)")
plt.ylabel("Number of Trips")
savefig("07_tip_by_vendor")

plt.figure(figsize=(9, 5))
sns.histplot(data=df[df["tip_amount"] > 10], x="tip_amount", hue="VendorID", bins=50,
             multiple="layer", palette=[PRIMARY, DARK])
plt.title("Tip Amount Distribution by Vendor (Tips > $10)")
plt.xlabel("Tip Amount ($)")
plt.ylabel("Number of Trips")
savefig("08_tip_by_vendor_over10")

stats["tip_amount_mean"] = float(df["tip_amount"].mean())
stats["zero_tip_pct"] = float((df["tip_amount"] == 0).mean() * 100)
vendor_high_tips = df[df["tip_amount"] > 10]["VendorID"].value_counts().to_dict()
stats["vendor_high_tip_counts"] = {str(k): int(v) for k, v in vendor_high_tips.items()}

# ---------------------------------------------------------------
# 4. Passenger count vs mean tip
# ---------------------------------------------------------------
mean_tips = df.groupby("passenger_count")["tip_amount"].mean().reset_index().rename(
    columns={"tip_amount": "mean_tip"})
plt.figure(figsize=(9, 5))
sns.barplot(x="passenger_count", y="mean_tip", data=mean_tips, color=PRIMARY)
plt.title("Mean Tip Amount by Passenger Count")
plt.xlabel("Passenger Count")
plt.ylabel("Mean Tip Amount ($)")
savefig("09_mean_tip_by_passengers")

stats["mean_tip_by_passenger_count"] = {str(int(r.passenger_count)): float(r.mean_tip)
                                          for r in mean_tips.itertuples()}
pc_counts = df["passenger_count"].value_counts().sort_index()
stats["passenger_count_distribution"] = {str(int(k)): int(v) for k, v in pc_counts.items()}
stats["solo_rider_pct"] = float((df["passenger_count"] == 1).mean() * 100)
stats["zero_passenger_rows"] = int((df["passenger_count"] == 0).sum())

# ---------------------------------------------------------------
# 5. Seasonality — month
# ---------------------------------------------------------------
month_order = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]
monthly_rides = df["month"].value_counts().reindex(month_order)

plt.figure(figsize=(10, 5))
sns.barplot(x=monthly_rides.index, y=monthly_rides.values, color=ACCENT)
plt.title("Total Rides by Month")
plt.xlabel("Month")
plt.ylabel("Total Rides")
plt.xticks(rotation=35, ha="right")
savefig("10_rides_by_month")

stats["rides_by_month"] = {k: int(v) for k, v in monthly_rides.items()}
stats["busiest_month"] = str(monthly_rides.idxmax())
stats["quietest_month"] = str(monthly_rides.idxmin())

# ---------------------------------------------------------------
# 6. Seasonality — day of week
# ---------------------------------------------------------------
day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

plt.figure(figsize=(9, 5))
sns.countplot(x="day", data=df, order=day_order, color=PRIMARY)
plt.title("Total Rides by Day of Week")
plt.xlabel("Day of Week")
plt.ylabel("Total Rides")
savefig("11_rides_by_day")

day_counts = df["day"].value_counts().reindex(day_order)
stats["rides_by_day"] = {k: int(v) for k, v in day_counts.items()}
stats["busiest_day"] = str(day_counts.idxmax())
stats["quietest_day"] = str(day_counts.idxmin())

plt.figure(figsize=(9, 5))
sns.barplot(x="day", y="total_amount", data=df, estimator=np.sum, order=day_order, color=DARK)
plt.title("Total Revenue by Day of Week")
plt.xlabel("Day of Week")
plt.ylabel("Total Revenue ($)")
plt.gca().yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
savefig("12_revenue_by_day")

day_revenue = df.groupby("day")["total_amount"].sum().reindex(day_order)
stats["revenue_by_day"] = {k: float(v) for k, v in day_revenue.items()}
stats["highest_revenue_day"] = str(day_revenue.idxmax())

# ---------------------------------------------------------------
# 7. Seasonality — month revenue
# ---------------------------------------------------------------
monthly_revenue = df.groupby("month")["total_amount"].sum().reindex(month_order)
plt.figure(figsize=(10, 5))
sns.barplot(x=monthly_revenue.index, y=monthly_revenue.values, color=ACCENT)
plt.title("Total Revenue by Month")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.gca().yaxis.set_major_formatter(mticker.StrMethodFormatter("${x:,.0f}"))
plt.xticks(rotation=35, ha="right")
savefig("13_revenue_by_month")

stats["revenue_by_month"] = {k: float(v) for k, v in monthly_revenue.items()}
stats["highest_revenue_month"] = str(monthly_revenue.idxmax())

# ---------------------------------------------------------------
# 8. Distance vs fare relationship
# ---------------------------------------------------------------
plt.figure(figsize=(9, 5.5))
sns.scatterplot(x="trip_distance", y="total_amount", data=df, alpha=0.4, color=DARK, s=18)
plt.title("Trip Distance vs. Total Fare Amount")
plt.xlabel("Trip Distance (miles)")
plt.ylabel("Total Amount ($)")
savefig("14_distance_vs_amount")

corr = df[["trip_distance", "total_amount"]].corr().iloc[0, 1]
stats["distance_amount_correlation"] = float(corr)

# ---------------------------------------------------------------
# 9. Drop-off locations
# ---------------------------------------------------------------
stats["unique_dropoff_locations"] = int(df["DOLocationID"].nunique())
distance_by_dropoff = (
    df.groupby("DOLocationID")["trip_distance"].mean().sort_values(ascending=False)
)
top10 = distance_by_dropoff.head(10)

plt.figure(figsize=(9, 5))
sns.barplot(x=top10.index.astype(str), y=top10.values, color=PRIMARY, order=top10.index.astype(str))
plt.title("Top 10 Drop-off Zones by Average Trip Distance")
plt.xlabel("Drop-off Location ID")
plt.ylabel("Average Trip Distance (miles)")
savefig("15_top_dropoff_distance")

stats["top10_dropoff_avg_distance"] = {str(k): float(v) for k, v in top10.items()}

# ---------------------------------------------------------------
# Save stats
# ---------------------------------------------------------------
with open("stats.json", "w") as f:
    json.dump(stats, f, indent=2)

print("Done. Generated", len(list(__import__('pathlib').Path(OUT).glob('*.png'))), "images.")
print(json.dumps(stats, indent=2)[:2000])
