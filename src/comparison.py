import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

# Load weekly simulated dataset
df = pd.read_csv("data/simulated_weekly_data.csv")

# Calculate city-wise averages
summary = df.groupby("city").agg({
    "density_vehicles_per_km_lane": "mean",
    "speed_km_per_hour": "mean",
    "flow_vehicles_per_hour_lane": "mean"
}).round(2)

print("\nTRICHY VS MADURAI TRAFFIC COMPARISON")
print("-----------------------------------")
print(summary)

summary.to_csv("outputs/city_comparison_summary.csv")

# Daily average comparison
daily = df.groupby(["day", "city"], sort=False).agg({
    "density_vehicles_per_km_lane": "mean",
    "speed_km_per_hour": "mean",
    "flow_vehicles_per_hour_lane": "mean"
}).reset_index()

# Density comparison
plt.figure(figsize=(10, 5))
for city in df["city"].unique():
    subset = daily[daily["city"] == city]
    plt.plot(
        subset["day"],
        subset["density_vehicles_per_km_lane"],
        marker="o",
        label=city
    )

plt.title("Seven-Day Average Traffic Density")
plt.xlabel("Day")
plt.ylabel("Density (vehicles/km/lane)")
plt.xticks(rotation=30)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/density_comparison.png", dpi=300)
plt.close()

# Speed comparison
plt.figure(figsize=(10, 5))
for city in df["city"].unique():
    subset = daily[daily["city"] == city]
    plt.plot(
        subset["day"],
        subset["speed_km_per_hour"],
        marker="o",
        label=city
    )

plt.title("Seven-Day Average Traffic Speed")
plt.xlabel("Day")
plt.ylabel("Speed (km/hour)")
plt.xticks(rotation=30)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/speed_comparison.png", dpi=300)
plt.close()

# Flow comparison
plt.figure(figsize=(10, 5))
for city in df["city"].unique():
    subset = daily[daily["city"] == city]
    plt.plot(
        subset["day"],
        subset["flow_vehicles_per_hour_lane"],
        marker="o",
        label=city
    )

plt.title("Seven-Day Average Traffic Flow")
plt.xlabel("Day")
plt.ylabel("Flow (vehicles/hour/lane)")
plt.xticks(rotation=30)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/flow_comparison.png", dpi=300)
plt.close()

print("\nComparative analysis completed!")
print("Three comparison graphs generated.")
print("Summary saved in outputs/city_comparison_summary.csv")
