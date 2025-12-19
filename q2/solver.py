import math

def solve_pairings(flights, pairings, log=False):
    best_cost = math.inf
    best_solution = None
    nodes = 0

    # we can sort the pairings for faster results from dfs
    pairings = sorted(pairings, key=lambda p: p[0] / len(p[1]))

    def dfs(remaining, current, cost):
        nonlocal best_cost, best_solution, nodes
        nodes += 1

        if not remaining:
            if cost < best_cost:
                best_cost = cost
                best_solution = list(current)
                if log:
                    print(f"New best cost: {best_cost}")
            return

        # Lower bound (safe)
        candidates = [p[0] for p in pairings if p[1] & remaining]
        if not candidates:
            return
        if cost + min(candidates) >= best_cost:
            return

        # Branch on one uncovered flight
        f = next(iter(remaining))

        for c, covered in pairings:
            if f not in covered:
                continue
            if not covered.issubset(remaining):
                continue

            dfs(
                remaining - covered,
                current + [covered],
                cost + c
            )

    dfs(set(flights), [], 0)

    if log:
        print(f"Nodes explored: {nodes}")

    return best_solution, best_cost
