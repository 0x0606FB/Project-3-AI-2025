# heuristics.py

def dom_wdeg(assignment, csp):
    unassigned = [v for v in csp.variables if v not in assignment]

    def weighted_degree(v):
        return sum(1 for n in csp.neighbors[v] if n not in assignment)

    return min(
        unassigned,
        key=lambda v: len(csp.domains[v]) / max(1, weighted_degree(v))
    )
