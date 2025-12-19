# main.py
from parser import parse_instance
from rlfap import build_rlfap_csp
from heuristics import dom_wdeg

from aima_python.csp import backtracking_search, forward_checking, mac
import time
import csv

def run(instance_id, report_file="report.csv"):
    print(f"Running instance {instance_id}")

    # Parse files and build CSP
    n_vars, var_domains, domains, constraints = parse_instance(instance_id)
    csp = build_rlfap_csp(n_vars, var_domains, domains, constraints)

    # csp debug
    degrees = [len(csp.neighbors[v]) for v in csp.variables]
    print("Min/Avg/Max degrees:", min(degrees), sum(degrees) / len(degrees), max(degrees))

    for v in range(5):
        print(f"x_{v} domain: {csp.domains[v]}")

    print(f"{n_vars} variables, {len(constraints)} constraints")

    solvers = [
        ("FC", forward_checking),
        ("MAC", mac),
        # ("FC-CBJ", fc_cbj)  # Placeholder if implemented
    ]

    # Prepare CSV report
    with open(report_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Solver", "Time(s)", "SolutionFound", "NodesExplored", "Solution"])

        for name, inference in solvers:
            start = time.time()
            solution = backtracking_search(
                csp,
                select_unassigned_variable=dom_wdeg,
                inference=inference
            )
            end = time.time()

            nodes = getattr(csp, "nassigns", "N/A")  # Track nodes explored
            found = "YES" if solution else "NO"

            # Flatten solution as string for CSV
            sol_str = (
                ",".join(f"x_{v}={solution[v]}" for v in sorted(solution))
                if solution else ""
            )

            print(f"{name}: Solution found: {found}, Time: {end-start:.2f}s, Nodes: {nodes}")
            writer.writerow([name, f"{end-start:.2f}", found, nodes, sol_str])

    print(f"Report saved to {report_file}")


if __name__ == "__main__":
    run("7-w1-f4")
