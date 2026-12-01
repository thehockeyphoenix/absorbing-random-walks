def solve_grid(n, traps, tol=1e-9):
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
                    moves.append((r - 1, c))
                if r < n - 1:
                    moves.append((r + 1, c))
                if c > 0:
                    moves.append((r, c - 1))
                if c < n - 1:
                    moves.append((r, c + 1))

                k = len(moves)
                new_e = 1.0 + sum(E[nr][nc] for nr, nc in moves) / k
                new_p = sum(P[nr][nc] for nr, nc in moves) / k

                max_diff = max(max_diff, abs(new_e - E[r][c]), abs(new_p - P[r][c]))
                E[r][c] = new_e
                P[r][c] = new_p

        if max_diff < tol:
            break

    mid = n // 2
    return E[mid][mid], P[mid][mid] * 100

for n in [5, 7, 9]:
    mid = n // 2
    results = []
    for r in range(n):
        for c in range(n):
            if (r, c) in [(0, 0), (mid, mid)]:
                continue
            steps, pct = solve_grid(n, [(0, 0), (r, c)])
            results.append(((r, c), steps, pct))

    fastest = min(results, key=lambda x: x[1])
    slowest = max(results, key=lambda x: x[1])
    max_cap = max(results, key=lambda x: x[2])
    c11 = next(x for x in results if x[0] == (1, 1))

    print(f"Grid {n}x{n} (Start=({mid}, {mid}), Trap 1=(0, 0)):")
    print(f"  Fastest:     {fastest[0]} -> {fastest[1]:.2f} steps ({fastest[2]:.1f}%)")
    print(f"  Slowest:     {slowest[0]} -> {slowest[1]:.2f} steps ({slowest[2]:.1f}%)")
    print(f"  Max capture: {max_cap[0]} -> {max_cap[1]:.2f} steps ({max_cap[2]:.1f}%)")
    print(f"  Cell (1, 1): {c11[0]} -> {c11[1]:.2f} steps ({c11[2]:.1f}%)")
