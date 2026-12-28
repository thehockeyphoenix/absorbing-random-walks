def solve_exact(n, trap1, trap2, tol=1e-9):
    steps = [[0.0] * n for _ in range(n)]
    prob2 = [[0.0] * n for _ in range(n)]
    prob2[trap2[0]][trap2[1]] = 1.0

    while True:
        max_diff = 0.0
        for r in range(n):
            for c in range(n):
                if (r, c) == trap1 or (r, c) == trap2:
                    continue

                total_s = 0.0
                total_p = 0.0
                count = 0
                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n:
                        total_s += steps[nr][nc]
                        total_p += prob2[nr][nc]
                        count += 1

                new_s = 1.0 + total_s / count
                new_p = total_p / count

                diff = max(abs(new_s - steps[r][c]), abs(new_p - prob2[r][c]))
                if diff > max_diff:
                    max_diff = diff

                steps[r][c] = new_s
                prob2[r][c] = new_p

        if max_diff < tol:
            break

    mid = n // 2
    return steps[mid][mid], prob2[mid][mid]


def check_grid(n, trap1):
    mid = n // 2
    start = (mid, mid)
    best_fast = None
    best_slow = None
    best_share = None
    choke_p = 0.0
    shield_p = 0.0

    for r in range(n):
        for c in range(r, n):
            if (r, c) == trap1 or (r, c) == start:
                continue
            s, p = solve_exact(n, trap1, (r, c))

            if best_fast is None or s < best_fast[0]:
                best_fast = (s, (r, c))
            if best_slow is None or s > best_slow[0]:
                best_slow = (s, (r, c))
            if best_share is None or p > best_share[0]:
                best_share = (p, (r, c))

            if (r, c) == (trap1[0] + 1, trap1[1] + 1):
                choke_p = p
            if (r, c) == (mid - 1, mid):
                shield_p = p

    print(
        f"{n}x{n} | fast: {best_fast[1]} ({best_fast[0]:.2f}s) | "
        f"slow: {best_slow[1]} ({best_slow[0]:.2f}s) | "
        f"max share: {best_share[1]} ({best_share[0]*100:.2f}%) | "
        f"diag: {choke_p*100:.2f}% vs shield: {shield_p*100:.2f}%"
    )


def check_edge(n):
    mid = n // 2
    trap1 = (0, mid)
    start = (mid, mid)
    best_share = None
    below_p = 0.0
    shield_p = 0.0

    for r in range(n):
        for c in range(mid, n):
            if (r, c) == trap1 or (r, c) == start:
                continue
            s, p = solve_exact(n, trap1, (r, c))
            if best_share is None or p > best_share[0]:
                best_share = (p, (r, c))
            if (r, c) == (1, mid):
                below_p = p
            if (r, c) == (mid - 1, mid):
                shield_p = p

    print(
        f"{n}x{n} | max share: {best_share[1]} ({best_share[0]*100:.2f}%) | "
        f"(1,mid): {below_p*100:.2f}% vs shield: {shield_p*100:.2f}%"
    )


print("Trap 1 at corner (0, 0):")
for n in [5, 7, 9, 11, 13, 15]:
    check_grid(n, (0, 0))

print("\nTrap 1 at interior (1, 1):")
for n in [5, 7, 9, 11]:
    check_grid(n, (1, 1))

print("\nTrap 1 at edge (0, mid):")
for n in [5, 7, 9, 11]:
    check_edge(n)
