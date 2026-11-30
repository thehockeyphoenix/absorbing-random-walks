import matplotlib.pyplot as plt

sizes = [3, 5, 7, 9, 11, 13, 15]
sim_steps = [5.97, 31.42, 79.98, 162.11, 279.62, 415.58, 606.94]
exact_steps = [6.00, 31.47, 82.71, 163.56, 276.77, 424.51, 608.56]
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
    [nan, 45.76, 33.27, 30.84, 35.94],
    [45.62, 29.48, 18.73, 20.93, 27.61],
    [34.21, 18.73, nan, 14.04, 23.50],
    [31.24, 21.48, 14.09, 17.48, 24.96],
    [36.17, 27.67, 23.55, 25.21, 31.58],
]

capture_grid = [
    [nan, 71.2, 67.5, 60.0, 50.5],
    [71.7, 83.3, 82.6, 70.7, 59.0],
    [67.5, 83.3, nan, 76.2, 62.5],
    [59.0, 69.4, 75.2, 67.8, 58.9],
    [50.2, 59.0, 62.1, 57.7, 50.4],
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.5))

im1 = ax1.imshow(avg_steps_grid, cmap="viridis_r")
ax1.set_title("Avg Steps by Trap 2 Position")
fig.colorbar(im1, ax=ax1, fraction=0.046, pad=0.04)

im2 = ax2.imshow(capture_grid, cmap="YlOrRd")
ax2.set_title("Trap 2 Capture Share (%)")
fig.colorbar(im2, ax=ax2, fraction=0.046, pad=0.04)

for ax, data, suffix, thresh in [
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
                val = data[r][c]
                color = "white" if val > thresh else "black"
                ax.text(c, r, f"{val:.1f}{suffix}", ha="center", va="center", fontsize=8, color=color)

plt.tight_layout()
plt.savefig("trap_heatmap.png", dpi=150)
plt.close()

weights = [1, 2, 3, 4]
bias_exact_steps = [31.47, 15.68, 10.07, 8.00]
bias_sim_steps = [31.42, 15.92, 10.04, 7.90]
bias_exact_pct = [50.0, 96.8, 99.5, 99.8]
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
