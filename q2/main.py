# main.py
from solver import solve_pairings

#parser block
def read_instance(filename):
    pairings = []

    with open(filename, "r", encoding="utf-8") as f:
        # First line: N flights, M pairings
        first = f.readline().split()
        N = int(first[0])
        M = int(first[1])

        # Flights are 1..N
        flights = set(range(1, N + 1))

        for _ in range(M):
            parts = list(map(int, f.readline().split()))
            cost = parts[0]
            k = parts[1]
            covered = set(parts[2:2 + k])

            pairings.append((cost, covered))

    return flights, pairings

#main block
if __name__ == "__main__":
    filename = "pairings/22x685.txt"   # change instance here

    flights, pairings = read_instance(filename)

    print(f"Instance {filename}")
    print(f"Flights: {len(flights)}, Pairings: {len(pairings)}")

    solution, cost = solve_pairings(
        flights,
        pairings,
        log=False      # set True for logging
    )

    if solution is None:
        print("No solution")
    else:
        print("Solution:", solution)
        print("Total cost:", cost)

        # quick sanity check
        covered = set().union(*solution)
        assert covered == flights, "ERROR: Not all flights covered"
