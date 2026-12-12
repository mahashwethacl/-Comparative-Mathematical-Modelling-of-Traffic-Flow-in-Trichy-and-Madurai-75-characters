import pandas as pd
import numpy as np
import os

os.makedirs("outputs", exist_ok=True)
os.makedirs("documentation", exist_ok=True)

# Load simulated traffic dataset
df = pd.read_csv("data/simulated_weekly_data.csv")

# Model parameter
jam_density = 120

# Calculate density ratio
df["density_ratio"] = (
    df["density_vehicles_per_km_lane"] / jam_density
)

# Illustrative density classification
def classify_density(ratio):
    if ratio < 0.40:
        return "Low"
    elif ratio < 0.70:
        return "Moderate"
    else:
        return "High"

df["density_category"] = df["density_ratio"].apply(
    classify_density
)

# City-wise statistical analysis
city_summary = df.groupby("city").agg(
    Average_Density=("density_vehicles_per_km_lane", "mean"),
    Average_Speed=("speed_km_per_hour", "mean"),
    Average_Flow=("flow_vehicles_per_hour_lane", "mean"),
    Maximum_Density=("density_vehicles_per_km_lane", "max"),
    Minimum_Speed=("speed_km_per_hour", "min")
).round(2)

city_summary.to_csv("outputs/final_city_statistics.csv")

# Time-period analysis
period_summary = df.groupby(
    ["city", "period"]
).agg(
    Average_Density=("density_vehicles_per_km_lane", "mean"),
    Average_Speed=("speed_km_per_hour", "mean"),
    Average_Flow=("flow_vehicles_per_hour_lane", "mean")
).round(2)

period_summary.to_csv("outputs/period_analysis.csv")

# Density category frequency
category_summary = df.groupby(
    ["city", "density_category"]
).size().unstack(fill_value=0)

category_summary.to_csv("outputs/density_category_summary.csv")

# Identify highest-density period for each city
peak_period = period_summary.groupby(level=0)[
    "Average_Density"
].idxmax()

# Create research report
report = []

report.append("# Trichy vs Madurai: Mathematical Traffic Analysis\n")
report.append("## 1. Study Overview\n")
report.append(
    "This study compares simulated seven-day traffic patterns "
    "for Tiruchirappalli and Madurai using the Greenshields model.\n"
)
report.append(
    "**Data limitation:** All observations in this analysis are "
    "simulated and are not actual traffic measurements.\n"
)

report.append("## 2. City-wise Statistical Results\n")
report.append(city_summary.to_string())
report.append("\n\n## 3. Time-period Analysis\n")
report.append(period_summary.to_string())
report.append("\n\n## 4. Density Classification\n")
report.append(category_summary.to_string())

report.append("\n\n## 5. Highest-density Period\n")
for city, period in peak_period.items():
    report.append(
        f"- {city}: {period[1]} "
        f"(average density: "
        f"{period_summary.loc[period, 'Average_Density']:.2f} "
        f"vehicles/km/lane)"
    )

report.append("\n\n## 6. Mathematical Interpretation\n")
report.append(
    "The Greenshields model assumes a linear relationship "
    "between speed and density. As density increases, speed "
    "decreases. Traffic flow initially increases and then "
    "decreases after critical density is crossed.\n"
)

report.append(
    "The density ratio is calculated as k/kj, where k is "
    "vehicle density and kj is assumed jam density. The Low, "
    "Moderate and High categories are illustrative thresholds, "
    "not official congestion standards.\n"
)

report.append("\n## 7. Limitations\n")
report.append(
    "- The dataset is simulated, not field-observed.\n"
    "- Free-flow speed and jam density are assumed.\n"
    "- The study uses four representative periods per day.\n"
    "- Real-world validation is required before drawing "
    "conclusions about actual city traffic.\n"
)

with open(
    "documentation/results_report.md",
    "w",
    encoding="utf-8"
) as file:
    file.write("\n".join(report))

# Save the classified dataset
df.to_csv("outputs/classified_traffic_data.csv", index=False)

print("\nFINAL MATHEMATICAL ANALYSIS COMPLETED")
print("-------------------------------------")

print("\nCITY-WISE RESULTS")
print(city_summary)

print("\nTIME-PERIOD RESULTS")
print(period_summary)

print("\nHIGHEST-DENSITY PERIOD")
for city, period in peak_period.items():
    print(f"{city}: {period[1]}")

print("\nGenerated files:")
print("outputs/final_city_statistics.csv")
print("outputs/period_analysis.csv")
print("outputs/density_category_summary.csv")
print("outputs/classified_traffic_data.csv")
print("documentation/results_report.md")

print("\nAll findings are based on simulated data.")
