def solve_grid(n, traps, weight_rd=1, tol=1e-9):
    E = [[0.0] * n for _ in range(n)]
    P = [[0.0] * n for _ in range(n)]
    P[traps[1][0]][traps[1][1]] = 1.0

    while True:
        max_diff = 0.0
        for r in range(n):
            for c in range(n):
                if (r, c) in traps:
                    continue
                moves = []
                if r > 0:
                    moves.append((r - 1, c, 1))
                if r < n - 1:
                    moves.append((r + 1, c, weight_rd))
                if c > 0:
                    moves.append((r, c - 1, 1))
                if c < n - 1:
                    moves.append((r, c + 1, weight_rd))

                total_w = sum(w for _, _, w in moves)
                new_e = 1.0 + sum(w * E[nr][nc] for nr, nc, w in moves) / total_w
                new_p = sum(w * P[nr][nc] for nr, nc, w in moves) / total_w

                max_diff = max(max_diff, abs(new_e - E[r][c]), abs(new_p - P[r][c]))
                E[r][c] = new_e
                P[r][c] = new_p

        if max_diff < tol:
            break

    mid = n // 2
    return E[mid][mid], P[mid][mid] * 100.0


if __name__ == "__main__":
    print("Grid Scaling (Exact):")
    for n in [3, 5, 7, 9, 11, 13, 15]:
        steps, _ = solve_grid(n, [(0, 0), (n - 1, n - 1)])
        print(f"{n}x{n}: {steps:.2f} steps")

    print("\nBiased Walk 5x5 (Exact):")
    for w in [1, 2, 3, 4]:
        steps, pct = solve_grid(5, [(0, 0), (4, 4)], weight_rd=w)
        print(f"Weight {w}: {steps:.2f} steps, hits (4, 4) = {pct:.1f}%")
