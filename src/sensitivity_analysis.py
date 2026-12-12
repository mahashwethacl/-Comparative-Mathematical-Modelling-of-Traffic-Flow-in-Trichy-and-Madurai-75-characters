import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

# Base model parameters
vf_base = 60
kj_base = 120
density_base = 50

# Sensitivity ranges
density_values = np.array([20, 30, 40, 50, 60, 70, 80, 90, 100])
vf_values = [40, 50, 60, 70, 80]
kj_values = [80, 100, 120, 140, 160]

# 1. Density sensitivity
density_results = []

for k in density_values:
    speed = vf_base * (1 - k / kj_base)
    flow = k * speed

    density_results.append({
        "Density": k,
        "Speed": speed,
        "Flow": flow
    })

density_df = pd.DataFrame(density_results)
density_df.to_csv("outputs/density_sensitivity.csv", index=False)

# 2. Free-flow speed sensitivity
vf_results = []

for vf in vf_values:
    speed = vf * (1 - density_base / kj_base)
    flow = density_base * speed

    vf_results.append({
        "Free_Flow_Speed": vf,
        "Density": density_base,
        "Speed": speed,
        "Flow": flow
    })

vf_df = pd.DataFrame(vf_results)
vf_df.to_csv("outputs/speed_parameter_sensitivity.csv", index=False)

# 3. Jam density sensitivity
kj_results = []

for kj in kj_values:
    speed = vf_base * (1 - density_base / kj)
    flow = density_base * speed

    kj_results.append({
        "Jam_Density": kj,
        "Density": density_base,
        "Speed": speed,
        "Flow": flow
    })

kj_df = pd.DataFrame(kj_results)
kj_df.to_csv("outputs/jam_density_sensitivity.csv", index=False)

# Graph 1: Density sensitivity
plt.figure(figsize=(8, 5))
plt.plot(density_df["Density"], density_df["Flow"], marker="o")
plt.xlabel("Vehicle Density (vehicles/km/lane)")
plt.ylabel("Traffic Flow (vehicles/hour/lane)")
plt.title("Sensitivity of Traffic Flow to Vehicle Density")
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/density_sensitivity.png", dpi=300)
plt.close()

# Graph 2: Free-flow speed sensitivity
plt.figure(figsize=(8, 5))
plt.plot(vf_df["Free_Flow_Speed"], vf_df["Flow"], marker="o")
plt.xlabel("Free-Flow Speed (km/hour)")
plt.ylabel("Traffic Flow (vehicles/hour/lane)")
plt.title("Sensitivity to Free-Flow Speed")
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/free_flow_sensitivity.png", dpi=300)
plt.close()

# Graph 3: Jam density sensitivity
plt.figure(figsize=(8, 5))
plt.plot(kj_df["Jam_Density"], kj_df["Flow"], marker="o")
plt.xlabel("Jam Density (vehicles/km/lane)")
plt.ylabel("Traffic Flow (vehicles/hour/lane)")
plt.title("Sensitivity to Jam Density")
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/jam_density_sensitivity.png", dpi=300)
plt.close()

print("\nSENSITIVITY ANALYSIS COMPLETED")
print("--------------------------------")
print("\nDensity sensitivity:")
print(density_df.round(2).to_string(index=False))

print("\nFree-flow speed sensitivity:")
print(vf_df.round(2).to_string(index=False))

print("\nJam density sensitivity:")
print(kj_df.round(2).to_string(index=False))

print("\nThree sensitivity graphs generated.")
print("Three CSV result tables generated.")
