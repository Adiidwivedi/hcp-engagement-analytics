"""Flags clinicians with declining prescription trends and scores each rep.

Run from the repository root:  python analysis.py
"""
from pathlib import Path

import numpy as np
import pandas as pd

visits = pd.read_csv("data/visits.csv", parse_dates=["visit_date"])
reps = pd.read_csv("data/reps.csv")
out = Path("outputs")
out.mkdir(exist_ok=True)


def slope_per_month(g):
    """Linear trend of post-visit prescriptions, in prescriptions per 30 days."""
    days = (g.visit_date - g.visit_date.min()).dt.days
    return np.polyfit(days, g.prescriptions_after, 1)[0] * 30


# Clinicians need at least 4 visits on different dates for a trend
rows = [(d, len(g), slope_per_month(g)) for d, g in visits.groupby("doctor_id")
        if len(g) >= 4 and g.visit_date.nunique() > 1]
trend = pd.DataFrame(rows, columns=["doctor_id", "visits", "slope_per_month"])
declining = trend[trend.slope_per_month < 0].sort_values("slope_per_month")
declining.to_csv(out / "declining_clinicians.csv", index=False)

# Rep score: prescriptions per visit, plus average lift over the pre-visit level
visits["lift"] = visits.prescriptions_after - visits.prescriptions_before
score = (visits.groupby("rep_id")
         .agg(visits=("visit_id", "count"),
              prescriptions_per_visit=("prescriptions_after", "mean"),
              avg_lift=("lift", "mean"))
         .reset_index()
         .merge(reps[["rep_id", "rep_name", "region"]], on="rep_id")
         .sort_values("avg_lift", ascending=False))
score.round(2).to_csv(out / "rep_effectiveness.csv", index=False)

print(f"Clinicians with a trend: {len(trend)}, declining: {len(declining)}")
print(score.head(3).round(2).to_string(index=False))
