import numpy as np
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

# Model parameters
vf = 60
kj = 120

# Density values
k = np.linspace(0, kj, 100)

# Greenshields model
v = vf * (1 - k / kj)
q = k * v

# Critical values
kc = kj / 2
qmax = vf * kj / 4

print("\nGREENS HIELDS TRAFFIC FLOW MODEL")
print("--------------------------------")
print(f"Free Flow Speed  : {vf} km/hour")
print(f"Jam Density      : {kj} vehicles/km/lane")
print(f"Critical Density : {kc} vehicles/km/lane")
print(f"Maximum Flow     : {qmax} vehicles/hour/lane")

# Density vs Speed
plt.figure(figsize=(8, 5))
plt.plot(k, v, linewidth=2)
plt.xlabel("Density (vehicles/km/lane)")
plt.ylabel("Speed (km/hour)")
plt.title("Greenshields Model: Density vs Speed")
plt.grid(True)
plt.savefig("outputs/density_vs_speed.png", dpi=300)
plt.close()

# Density vs Flow
plt.figure(figsize=(8, 5))
plt.plot(k, q, linewidth=2)
plt.xlabel("Density (vehicles/km/lane)")
plt.ylabel("Flow (vehicles/hour/lane)")
plt.title("Greenshields Model: Density vs Flow")
plt.grid(True)
plt.savefig("outputs/density_vs_flow.png", dpi=300)
plt.close()

print("\nGraphs successfully generated!")
