import json
import os
import matplotlib.pyplot as plt
from run_experiments import run_all

if os.path.exists("results.json"):
    with open("results.json") as f:
        data = json.load(f)
else:
    data = run_all()

sizes = data["grid_scaling"]["sizes"]
exact_steps = data["grid_scaling"]["exact_steps"]
sim_steps = [5.97, 31.42, 79.98, 162.11, 279.62, 415.58, 606.94]
steps_per_sq = [s / (n * n) for s, n in zip(exact_steps, sizes)]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

ax1.plot(sizes, exact_steps, "o-", label="Exact")
ax1.plot(sizes, sim_steps, "x--", label="Simulated (5,000 trials)")
ax1.set_title("Grid Size vs. Average Steps")
ax1.set_xlabel("Grid Width (n)")
ax1.set_ylabel("Steps to Trap")
ax1.set_xticks(sizes)
ax1.legend()
ax1.grid(True, alpha=0.3)

ax2.plot(sizes, steps_per_sq, "s-", color="tab:green")
ax2.set_title("Steps per Square (Exact / n^2)")
ax2.set_xlabel("Grid Width (n)")
ax2.set_ylabel("Steps per Square")
ax2.set_xticks(sizes)
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("grid_scaling.png", dpi=150)
plt.close()

nan = float("nan")
avg_steps_grid = [
    [nan if v is None else v for v in row]
    for row in data["trap_sweep_5x5"]["avg_steps"]
]
capture_grid = [
    [nan if v is None else v for v in row]
    for row in data["trap_sweep_5x5"]["capture_pct"]
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5))

im1 = ax1.imshow(avg_steps_grid, cmap="viridis_r")
ax1.set_title("Avg Steps by Trap 2 Position (Exact)")
fig.colorbar(im1, ax=ax1, fraction=0.046, pad=0.04)

im2 = ax2.imshow(capture_grid, cmap="YlOrRd")
ax2.set_title("Trap 2 Capture Share % (Exact)")
fig.colorbar(im2, ax=ax2, fraction=0.046, pad=0.04)

for ax, grid, suffix, thresh in [
    (ax1, avg_steps_grid, "", 32.0),
    (ax2, capture_grid, "%", 72.0),
]:
    ax.set_xticks(range(5))
    ax.set_yticks(range(5))
    ax.set_xlabel("Column")
    ax.set_ylabel("Row")
    for r in range(5):
        for c in range(5):
            if (r, c) == (0, 0):
                ax.text(c, r, "T1", ha="center", va="center", fontweight="bold")
            elif (r, c) == (2, 2):
                ax.text(c, r, "Start", ha="center", va="center", fontweight="bold")
            else:
                val = grid[r][c]
                color = "white" if val > thresh else "black"
                ax.text(c, r, f"{val:.1f}{suffix}", ha="center", va="center", fontsize=8, color=color)

plt.tight_layout()
plt.savefig("trap_heatmap.png", dpi=150)
plt.close()

weights = data["biased_walk_5x5"]["weights"]
bias_exact_steps = data["biased_walk_5x5"]["exact_steps"]
bias_sim_steps = [31.42, 15.92, 10.04, 7.90]
bias_exact_pct = data["biased_walk_5x5"]["exact_pct"]
bias_sim_pct = [50.6, 96.7, 99.3, 99.9]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

ax1.plot(weights, bias_exact_steps, "o-", label="Exact")
ax1.plot(weights, bias_sim_steps, "x--", label="Simulated")
ax1.set_title("Bias Weight vs. Average Steps")
ax1.set_xlabel("Down/Right Move Weight")
ax1.set_ylabel("Steps to Trap")
ax1.set_xticks(weights)
ax1.legend()
ax1.grid(True, alpha=0.3)

ax2.plot(weights, bias_exact_pct, "o-", label="Exact")
ax2.plot(weights, bias_sim_pct, "x--", label="Simulated")
ax2.set_title("Bias Weight vs. (4, 4) Capture %")
ax2.set_xlabel("Down/Right Move Weight")
ax2.set_ylabel("Hits on (4, 4) (%)")
ax2.set_xticks(weights)
ax2.set_ylim(40, 105)
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("biased_walk.png", dpi=150)
plt.close()

sizes = [5, 7, 9, 11, 13, 15]
choke_11 = [83.10, 81.33, 80.91, 80.77, 80.72, 80.69]
shield_mid = [82.79, 85.72, 87.15, 88.05, 88.70, 89.19]

plt.figure(figsize=(6, 4))
plt.plot(sizes, choke_11, marker="o", label="Trap 2 at (1, 1)")
plt.plot(sizes, shield_mid, marker="s", label="Trap 2 at (mid-1, mid)")
plt.xticks(sizes, [f"{n}x{n}" for n in sizes])
plt.xlabel("Grid Size")
plt.ylabel("Trap 2 Capture Share (%)")
plt.title("Corner Chokepoint vs. Start-Adjacent Trap")
plt.ylim(78, 92)
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("trap_crossover.png", dpi=150)
plt.close()
