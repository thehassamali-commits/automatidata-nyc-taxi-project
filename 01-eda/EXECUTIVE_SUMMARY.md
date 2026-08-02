# Executive Summary
### NYC Yellow Taxi 2017 — What the Data Tells Us

*A plain-language summary for stakeholders, managers, and anyone who wants the headline findings without the code.*

---

## The question we set out to answer

If you ran a taxi fleet, a city transportation office, or a ride-hailing business in New York City, what would you want to know? We looked at roughly 22,700 real taxi trips from 2017 to answer three practical questions:

1. **Does it cost what you'd expect?** Do longer trips reliably cost more, or is pricing unpredictable?
2. **How do passengers tip?** Is tipping consistent, and does anything (like group size) change it?
3. **When is the city busiest?** Which days and months bring in the most rides and the most revenue?

---

## The headline findings

### 1. Fare and distance move together — but not in lockstep

Trip distance is the single strongest factor behind the final fare. As distance goes up, the total amount charged goes up too, in a clear and predictable way. That said, the relationship isn't perfect — two trips of the same length can still end up with noticeably different totals, most likely because of tolls, wait-time charges, and surcharges layered on top of the base fare.

![Trip distance vs total fare](images/14_distance_vs_amount.png)

**What this means for a business:** distance-based pricing is fundamentally sound, but fare estimates that ignore tolls and surcharges will systematically under- or over-quote certain trips.

### 2. Most rides are short, solo trips — and a few are extreme outliers

The typical taxi ride covers about **1.6 miles** — a short hop, not a cross-town haul. **71% of all trips carry just one passenger.** At the same time, the data contains a handful of extreme values that don't reflect normal trips: one fare came in at **$1,200**, and 14 trips were recorded with a **negative total amount** (almost certainly refunds, corrections, or data-entry errors rather than real fares).

![Trip distance distribution](images/02_trip_distance_hist.png)

**What this means for a business:** plan capacity and pricing around the typical short, single-passenger ride — but build in a data-cleaning or fraud-review step to catch and explain the extreme outliers before they skew financial reporting.

### 3. Tipping is common, but far from guaranteed

The average tip is a little under **$2**, which works out to roughly **11% of the average fare** — a reasonable tip by most standards. However, **more than 1 in 3 trips (35%) end with no tip at all.** Group size has only a small effect on tipping generosity; solo riders and groups of five or six tip at fairly similar average rates, with slightly lower tipping among groups of three to four.

![Tip amount distribution](images/06_tip_amount_hist.png)

**What this means for a business:** don't assume tips will reliably cover driver income gaps — over a third of rides generate none. Any incentive program built around tipping should account for that variability.

### 4. Demand has a clear weekly and seasonal rhythm

Ridership builds steadily through the week, peaking on **Friday**, and dips on **Monday** and **Sunday**. Revenue follows a similar pattern, with **Thursday** bringing in the most total dollars despite Friday having slightly more individual trips — a sign that Thursday trips tend to run a bit longer or pricier on average. Across the year, **March** saw the most total rides, while **July** was the quietest month, consistent with a typical summer slowdown in city travel.

![Total rides by day of week](images/11_rides_by_day.png)
![Total revenue by month](images/13_revenue_by_month.png)

**What this means for a business:** driver scheduling, surge pricing, and marketing pushes are best concentrated midweek through Friday, with extra attention paid to keeping the late-summer months from underperforming.

---

## Bottom line

The data confirms several common-sense assumptions about NYC taxi travel — distance drives fare, weekdays are busier than weekends — while also surfacing two things worth acting on: a meaningful share of rides produce **no tip at all**, and a small number of trips contain **data-quality red flags** (a four-figure fare, negative totals) that should be reviewed rather than taken at face value in any financial summary.

## Recommendations

- **Build a routine outlier-review step** into any reporting pipeline so extreme fares (very high or negative) are flagged and explained before they reach a dashboard or P&L.
- **Don't budget on tips as guaranteed income** — design driver compensation with the ~35% no-tip rate in mind.
- **Align staffing and promotions with the weekly rhythm** — lean into Wednesday–Friday demand, and consider light-season incentives for July–September.
- **Treat distance-based fare estimates as a baseline, not a guarantee** — factor in tolls and surcharges for more accurate customer-facing quotes.

---

*For the full statistical methodology, data-cleaning steps, and complete chart set behind these findings, see the [Technical Report](TECHNICAL_REPORT.md).*
