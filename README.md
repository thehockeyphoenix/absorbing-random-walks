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
5. **Slowest setup:** Clustering both traps in the same corner (`(0, 0)` and `(0, 1)`) produces the longest walks (~45.7 steps), since the rest of the 5x5 grid has no trap at all.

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

## Exact vs. Simulated Verification
To check the accuracy of the Monte Carlo simulations, `exact_solver.py` solves for the expected steps directly from first-step conditioning. For any non-trap square, the expected steps to reach a trap equals 1 plus the weighted average of its valid neighbors. Updating every cell repeatedly until the change drops below `1e-9` gives the exact values below.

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
| Down/Right Weight | Exact Result | Simulated Result |
| :--- | :--- | :--- |
| 1 | 31.47s (50.0%) | 31.42s (50.6%) |
| 2 | 15.68s (96.8%) | 15.92s (96.7%) |
| 3 | 10.07s (99.5%) | 10.04s (99.3%) |
| 4 | 8.00s (99.8%) | 7.90s (99.9%) |

### Observation
Across all grid sizes and bias weights, the 5,000-trial Monte Carlo simulations stay within 0.2% to 3.3% of the exact iterative values. This confirms that the simulation code and boundary handling are working as intended.

## Trap Placement Scale Check (5x5 vs 7x7 vs 9x9)
To check whether the Experiment 2 findings hold on larger grids, `trap_scaling.py` runs the exact iterative solver over every valid Trap 2 position on 5x5, 7x7, and 9x9 grids with Trap 1 fixed at `(0, 0)` and the walker starting at `(n // 2, n // 2)`. Symmetric diagonal pairs (such as `(2, 3)` and `(3, 2)`) give identical exact values.

| Grid Size | Fastest Position (Min Steps) | Slowest Position (Max Steps) | Max Capture Share Position | Cell `(1, 1)` Share |
| :--- | :--- | :--- | :--- | :--- |
| 5x5 | `(2, 3)` : 14.05s (75.6%) | `(0, 1)` : 46.29s (71.5%) | `(1, 1)` : 83.1% (29.39s) | 83.1% (29.39s) |
| 7x7 | `(3, 4)` : 29.62s (80.7%) | `(0, 1)` : 130.78s (71.6%) | `(2, 3)` : 85.7% (36.38s) | 81.3% (96.50s) |
| 9x9 | `(4, 5)` : 51.28s (83.4%) | `(0, 1)` : 268.31s (71.7%) | `(3, 4)` : 87.1% (59.97s) | 80.9% (209.80s) |

### Observation
Testing larger grids reveals that the `(1, 1)` max-capture result from Experiment 2 is specific to the 5x5 grid. On 5x5, `(1, 1)` sits close to both `(0, 0)` and the center `(2, 2)`. On 7x7 and 9x9 grids, those two roles separate, and placing Trap 2 directly next to the start on the side facing `(0, 0)` (at `(mid - 1, mid)`) beats `(1, 1)` in capture share (85.7% vs 81.3% on 7x7, and 87.1% vs 80.9% on 9x9). Three patterns hold across all tested sizes: the 1-step neighbor away from Trap 1 is always fastest, placing Trap 2 next to `(0, 0)` at `(0, 1)` is always slowest, and all three remaining corners keep an exact 50.0% capture split.

## Next Steps
- Write a short PDF report summarizing all three experiments, the exact verification, the scale check, and the generated charts.
