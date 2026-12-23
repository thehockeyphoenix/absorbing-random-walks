import json
from exact_solver import solve_grid


def run_all():
    sizes = [3, 5, 7, 9, 11, 13, 15]
    exact_steps = []
    for n in sizes:
        steps, _ = solve_grid(n, [(0, 0), (n - 1, n - 1)])
        exact_steps.append(round(steps, 4))

    avg_steps_grid = [[None] * 5 for _ in range(5)]
    capture_grid = [[None] * 5 for _ in range(5)]
    for r in range(5):
        for c in range(5):
            if (r, c) in [(0, 0), (2, 2)]:
                continue
            steps, pct = solve_grid(5, [(0, 0), (r, c)])
            avg_steps_grid[r][c] = round(steps, 4)
            capture_grid[r][c] = round(pct, 4)

    weights = [1, 2, 3, 4]
    bias_exact_steps = []
    bias_exact_pct = []
    for w in weights:
        steps, pct = solve_grid(5, [(0, 0), (4, 4)], weight_rd=w)
        bias_exact_steps.append(round(steps, 4))
        bias_exact_pct.append(round(pct, 4))

    results = {
        "grid_scaling": {
            "sizes": sizes,
            "exact_steps": exact_steps,
        },
        "trap_sweep_5x5": {
            "avg_steps": avg_steps_grid,
            "capture_pct": capture_grid,
        },
        "biased_walk_5x5": {
            "weights": weights,
            "exact_steps": bias_exact_steps,
            "exact_pct": bias_exact_pct,
        },
    }

    with open("results.json", "w") as f:
        json.dump(results, f, indent=2)

    print("Saved exact results to results.json")
    return results


if __name__ == "__main__":
    run_all()
