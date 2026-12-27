# Absorbing Random Walks

A Python simulation project studying 2D absorbing random walks on square grids. A walker starts at the center of an n x n grid and moves randomly up, down, left, or right until it hits an absorbing trap state.

## Files
- `random_walk.py`: Simulates 10,000 walks on a 5x5 grid with traps at `(0, 0)` and `(4, 4)` and tracks average steps and trap distribution.
- `grid_scaling.py`: Runs 5,000 trials across grid sizes from 3x3 to 15x15 to see how average hitting time grows with grid area.
- `trap_placement.py`: Sweeps all 23 valid positions for Trap 2 on a 5x5 grid (10,000 trials each) while keeping Trap 1 fixed at `(0, 0)`.
- `biased_walk.py`: Tests directional drift on a 5x5 grid by weighting down and right moves higher than up and left moves over 5,000 trials.
- `exact_solver.py`: Computes exact expected steps and absorption probabilities by iteratively averaging neighbor values from first principles.
- `trap_scaling.py`: Runs the exact iterative solver across all valid Trap 2 positions on 5x5, 7x7, and 9x9 grids to test which 5x5 trap placement patterns hold at larger sizes.
- `plot_results.py`: Generates PNG charts (`grid_scaling.png`, `trap_heatmap.png`, and `biased_walk.png`) from the recorded simulation and exact solver data using `matplotlib`.
- `report.pdf`: Summary report covering all three experiments, exact verification, trap placement scale checks, and generated charts.

## How to Run
```bash
python random_walk.py
python grid_scaling.py
python trap_placement.py
python biased_walk.py
python exact_solver.py
python trap_scaling.py
python plot_results.py
```

## Experiment 1: Grid Scaling Results
Each grid starts the walker at the center `(n // 2, n // 2)` with two opposite corner traps at `(0, 0)` and `(n - 1, n - 1)` over 5,000 trials:

| Grid Size | Total Squares (n^2) | Average Steps to Trap | Steps per Square |
| :--- | :--- | :--- | :--- |
| 3x3 | 9 | 5.97 | 0.66 |
| 5x5 | 25 | 31.42 | 1.26 |
| 7x7 | 49 | 79.98 | 1.63 |
| 9x9 | 81 | 162.11 | 2.00 |
| 11x11 | 121 | 279.62 | 2.31 |
| 13x13 | 169 | 415.58 | 2.46 |
| 15x15 | 225 | 606.94 | 2.70 |

### Observation
As the grid gets larger, the average number of steps grows faster than the total number of squares (n^2). On a 3x3 grid, the walker takes about 0.66 steps per square. By 15x15, that ratio rises to 2.70 steps per square. Increasing the grid area by 25x (from 9 to 225 squares) causes the average hitting time to jump by more than 100x, because in a larger 2D grid the walker has much more room to wander in loops before landing directly on one of the two corner traps.

## Experiment 2: Full 5x5 Trap Placement Sweep
Starting from the center `(2, 2)`, Trap 1 stays fixed at `(0, 0)` while Trap 2 is tested on every other square (10,000 trials per square). Each cell shows `avg steps (Trap 2 hit %)`:

| Row \ Col | Col 0 | Col 1 | Col 2 | Col 3 | Col 4 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Row 0** | Trap 1 | 45.76s (71.2%) | 33.27s (67.5%) | 30.84s (60.0%) | 35.94s (50.5%) |
| **Row 1** | 45.62s (71.7%) | 29.48s (83.3%) | 18.73s (82.6%) | 20.93s (70.7%) | 27.61s (59.0%) |
| **Row 2** | 34.21s (67.5%) | 18.73s (83.3%) | Start | 14.04s (76.2%) | 23.50s (62.5%) |
| **Row 3** | 31.24s (59.0%) | 21.48s (69.4%) | 14.09s (75.2%) | 17.48s (67.8%) | 24.96s (58.9%) |
| **Row 4** | 36.17s (50.2%) | 27.67s (59.0%) | 23.55s (62.1%) | 25.21s (57.7%) | 31.58s (50.4%) |

### Key Observations
1. **Diagonal symmetry check:** Because both `(0, 0)` and `(2, 2)` lie on the main diagonal, swapping row and column coordinates should give the same result. The simulation confirms this: `(0, 1)` vs `(1, 0)` (45.76 vs 45.62 steps) and `(2, 3)` vs `(3, 2)` (14.04 vs 14.09 steps) match closely, showing that 10,000 trials keeps sampling noise low.
2. **Corner 50/50 split vs. coverage:** Placing Trap 2 in any of the other three corners (`(0, 4)`, `(4, 0)`, or `(4, 4)`) keeps the capture split right around 50% because all four corners are 4 grid steps from the center. However, opposite corners `(4, 4)` finish faster (31.58 steps) than adjacent corners `(0, 4)` or `(4, 0)` (~36.0 steps) because opposite corners cover both sides of the grid.
3. **Shielding vs. speed:** Both `(1, 2)` and `(2, 3)` are 1 step from the center. Placing Trap 2 at `(2, 3)` gives the fastest overall absorption on the grid (14.04 steps, 76.2% hits). Placing it at `(1, 2)` increases Trap 2's share to 82.6% because it sits between the center and `(0, 0)` and intercepts walkers heading toward Trap 1, but average steps jump to 18.73 because the bottom-right region is left open.
4. **The `(1, 1)` chokepoint:** Even though `(1, 1)` is 2 steps from the center, it achieves the highest capture share on the grid (83.3%). To reach `(0, 0)`, a walker must pass through `(0, 1)` or `(1, 0)`, and `(1, 1)` sits directly next to both of those entry cells.

## Experiment 3: Directional Bias (5x5 Grid)
Starting from `(2, 2)` with traps at `(0, 0)` and `(4, 4)`, down and right moves are given higher selection weights than up and left moves (weight 1) over 5,000 trials:

| Down/Right Weight | Move Ratio (Down/Right vs Up/Left) | Average Steps to Trap | Hits on `(4, 4)` |
| :--- | :--- | :--- | :--- |
| 1 (Unbiased) | 1 : 1 | 31.42 | 50.6% |
| 2 | 2 : 1 | 15.92 | 96.7% |
| 3 | 3 : 1 | 10.04 | 99.3% |
| 4 | 4 : 1 | 7.90 | 99.9% |

### Observation
Giving down and right moves a 2:1 weight cuts the average hitting time almost in half (31.42 down to 15.92 steps) and pushes absorption at `(4, 4)` from 50.6% to 96.7%. Because reaching `(0, 0)` requires multiple consecutive steps against the drift, even a moderate per-step bias makes it rare for the walker to reach the opposite corner.

## Exact vs Simulated Verification
`exact_solver.py` computes exact hitting times and trap absorption probabilities from first-step conditioning. For any non-trap square, the expected steps to reach a trap equals 1 plus the weighted average of its valid neighbors. Updating every cell repeatedly until the change drops below `1e-9` gives the exact values below.

### Grid Scaling Check
| Grid Size | Exact Steps | Simulated Steps | Relative Error |
| :--- | :--- | :--- | :--- |
| 3x3 | 6.00 | 5.97 | 0.5% |
| 5x5 | 31.47 | 31.42 | 0.2% |
| 7x7 | 82.71 | 79.98 | 3.3% |
| 9x9 | 163.56 | 162.11 | 0.9% |
| 11x11 | 276.77 | 279.62 | 1.0% |
| 13x13 | 424.51 | 415.58 | 2.1% |
| 15x15 | 608.56 | 606.94 | 0.3% |

### Biased Walk Check (5x5 Grid)
| Down/Right Weight | Exact Steps (Trap `(4, 4)` %) | Simulated Steps (Trap `(4, 4)` %) |
| :--- | :--- | :--- |
| 1 (Unbiased) | 31.47 (50.0%) | 31.42 (50.6%) |
| 2 | 15.68 (96.8%) | 15.92 (96.7%) |
| 3 | 10.07 (99.5%) | 10.04 (99.3%) |
| 4 | 8.00 (99.8%) | 7.90 (99.9%) |

### Observation
Across all grid sizes and bias weights, the 5,000-trial Monte Carlo simulations stay within 0.2% to 3.3% of the exact iterative values. This confirms that the simulation code and boundary handling are working as intended.

## Trap Placement Scale Check (5x5 to 15x15)

To check whether the Experiment 2 findings hold on larger grids, `trap_scaling.py` runs the exact iterative solver over every unique Trap 2 position (using diagonal symmetry) on 5x5 through 15x15 grids with Trap 1 fixed at `(0, 0)` and the walker starting at `(n // 2, n // 2)`.

| Grid Size | Fastest Position (Min Steps) | Slowest Position (Max Steps) | Max Capture Share Position | Cell `(1, 1)` Share |
| :--- | :--- | :--- | :--- | :--- |
| 5x5 | `(2, 3)`: 14.05s (75.6%) | `(0, 1)`: 46.29s (71.5%) | `(1, 1)`: 83.10% (29.39s) | 83.10% |
| 7x7 | `(3, 4)`: 29.62s (80.7%) | `(0, 1)`: 130.78s (71.6%) | `(2, 3)`: 85.72% (36.38s) | 81.33% |
| 9x9 | `(4, 5)`: 51.28s (83.4%) | `(0, 1)`: 268.31s (71.7%) | `(3, 4)`: 87.15% (59.97s) | 80.91% |
| 11x11 | `(5, 6)`: 79.07s (85.1%) | `(0, 1)`: 464.41s (71.7%) | `(4, 5)`: 88.05% (89.65s) | 80.77% |
| 13x13 | `(6, 7)`: 113.01s (86.3%) | `(0, 1)`: 723.39s (71.7%) | `(5, 6)`: 88.70% (125.45s) | 80.72% |
| 15x15 | `(7, 8)`: 153.09s (87.2%) | `(0, 1)`: 1048.83s (71.7%) | `(6, 7)`: 89.19% (167.39s) | 80.69% |

### Interior Test: Trap 1 at `(1, 1)` (4 Entry Squares vs. 2)

To test why `(1, 1)` loses its lead after 5x5, `trap_scaling.py` also moves Trap 1 from the corner `(0, 0)` (2 entry squares) to `(1, 1)` (4 entry squares):

| Grid Size | Max Capture Share Position | `(mid - 1, mid)` Share | Diagonal `(2, 2)` Share |
| :--- | :--- | :--- | :--- |
| 5x5 | `(1, 2)`: 65.83% | 65.83% | Start |
| 7x7 | `(2, 3)`: 77.12% | 77.12% | 73.64% |
| 9x9 | `(3, 4)`: 81.00% | 81.00% | 69.86% |
| 11x11 | `(4, 5)`: 83.12% | 83.12% | 68.74% |

### Observation

- **Why `(1, 1)` plateaus around ~80.7%:** To hit `(0, 0)`, a walker must step on `(0, 1)` or `(1, 0)` first. From `(0, 1)`, the walker has 3 equal moves: `(0, 0)`, `(1, 1)`, or `(0, 2)`. That local 3-way geometry around the corner never changes as the grid grows, so `(1, 1)` levels off near 80.7%.
- **Why `(mid - 1, mid)` keeps climbing:** On step 1 from the center, `(mid - 1, mid)` catches 25% of all walks immediately and stays close enough to catch returning walkers. As the grid grows, `(0, 0)` moves further away, so fewer walks survive long enough to reach the corner.
- **Why 5x5 is the only exception:** On 5x5, `(1, 1)` is only 2 steps from the center `(2, 2)` and borders both entry squares to `(0, 0)`. On 7x7 and larger, those two roles separate.
- **2-entry vs. 4-entry check:** Moving Trap 1 to `(1, 1)` gives it 4 neighbors instead of 2. Its diagonal neighbor `(2, 2)` can only border 2 of those 4 entrances, so its capture share drops to ~68-69% and `(mid - 1, mid)` wins on every grid size, including 5x5.
