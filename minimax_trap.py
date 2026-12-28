from trap_scaling import solve_exact


def run_minimax(n):
    mid = n // 2
    start = (mid, mid)
    results = []

    for r1 in range(mid + 1):
        for c1 in range(r1, mid + 1):
            t1 = (r1, c1)
            if t1 == start:
                continue

            best_p2 = -1.0
            best_t2 = None
            for r2 in range(n):
                for c2 in range(n):
                    t2 = (r2, c2)
                    if t2 == t1 or t2 == start:
                        continue
                    _, p2 = solve_exact(n, t1, t2)
                    if p2 > best_p2:
                        best_p2 = p2
                        best_t2 = t2

            results.append((best_p2, t1, best_t2))

    results.sort()
    print(f"Grid {n}x{n}:")
    for p2, t1, t2 in results[:4]:
        print(f"  Trap 1 {t1} -> best Trap 2 {t2} | Trap 2: {p2*100:.2f}% | Trap 1: {(1-p2)*100:.2f}%")


for n in [5, 7]:
    run_minimax(n)
