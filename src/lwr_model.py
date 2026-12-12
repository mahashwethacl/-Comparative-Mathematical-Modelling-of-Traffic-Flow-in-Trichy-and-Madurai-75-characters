import numpy as np
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

vf = 60.0
kj = 120.0
L = 5.0
T = 0.5
dx = 0.1

x = np.arange(0, L + dx, dx)
dt = 0.8 * dx / vf
steps = int(T / dt)

k = np.ones(len(x)) * 20.0
k[int(len(x) * 0.4):int(len(x) * 0.6)] = 80.0

def flux(density):
    return vf * density * (1 - density / kj)

snapshots = [k.copy()]
times = [0.0]

for n in range(steps):
    f = flux(k)
    k_new = k.copy()

    k_new[1:-1] = (
        0.5 * (k[2:] + k[:-2])
        - dt / (2 * dx) * (f[2:] - f[:-2])
    )

    k_new[0] = 20.0
    k_new[-1] = k_new[-2]
    k = np.clip(k_new, 0, kj)

    if (n + 1) % max(1, steps // 5) == 0:
        snapshots.append(k.copy())
        times.append((n + 1) * dt)

plt.figure(figsize=(10, 6))

for density, time in zip(snapshots, times):
    plt.plot(x, density, label=f"{time * 60:.1f} min")

plt.xlabel("Road Distance (km)")
plt.ylabel("Density (vehicles/km/lane)")
plt.title("LWR Traffic Flow Model")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("outputs/lwr_density_evolution.png", dpi=300)
plt.close()

print("LWR MODEL COMPLETED")
print("Simulation duration:", T * 60, "minutes")
print("Number of steps:", steps)
print("Mean density:", round(np.mean(k), 4))
print("Graph saved successfully!")
