
import numpy as np
import matplotlib.pyplot as plt

# Greenshields Model Parameters
free_flow_speed = 60       # km/hour
jam_density = 120          # vehicles/km/lane

# Vehicle density range
density = np.linspace(0, jam_density, 100)

# Greenshields equations
speed = free_flow_speed * (1 - density / jam_density)
flow = density * speed

# Maximum traffic flow
max_flow = (free_flow_speed * jam_density) / 4
critical_density = jam_density / 2

print("GRENSHIELDS TRAFFIC FLOW MODEL")
print("--------------------------------")
print(f"Free Flow Speed     : {free_flow_speed} km/h")
print(f"Jam Density         : {jam_density} vehicles/km/lane")
print(f"Critical Density    : {critical_density} vehicles/km/lane")
print(f"Maximum Traffic Flow: {max_flow} vehicles/hour/lane")

# Plot 1: Density vs Speed
plt.figure(figsize=(8, 5))
plt.plot(density, speed)
plt.xlabel("Vehicle Density (vehicles/km/lane)")
plt.ylabel("Speed (km/hour)")
plt.title("Greenshields Model: Density vs Speed")
plt.grid(True)
plt.savefig("outputs/density_vs_speed.png", dpi=300)
plt.show()

# Plot 2: Density vs Flow
plt.figure(figsize=(8, 5))
plt.plot(density, flow)
plt.xlabel("Vehicle Density (vehicles/km/lane)")
plt.ylabel("Traffic Flow (vehicles/hour/lane)")
plt.title("Greenshields Model: Density vs Traffic Flow")
plt.grid(True)
plt.savefig("outputs/density_vs_flow.png", dpi=300)
plt.show()
