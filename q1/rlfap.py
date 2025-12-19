# rlfap.py
from aima_python.csp import CSP

def build_rlfap_csp(n_vars, var_domains, domains, constraints):
    """
    n_vars: number of variables
    var_domains: dict {var_id: domain_id}
    domains: dict {domain_id: [values]}
    constraints: list of (x, y, op, k)
    """
    variables = list(range(n_vars))

    # ---------- CORRECT DOMAIN MAPPING ----------
    csp_domains = {}
    for v in variables:
        dom_id = var_domains[v]
        # Use the full list from domains[dom_id], no slicing, no conversion to set
        csp_domains[v] = list(domains[dom_id])

    # ---------- CONSTRAINTS ----------
    neighbors = {v: set() for v in variables}
    constraint_map = {}

    for x, y, op, k in constraints:
        neighbors[x].add(y)
        neighbors[y].add(x)
        constraint_map[(x, y)] = (op, k)
        constraint_map[(y, x)] = (op, k)  # both directions

    def constraint(x, vx, y, vy):
        # fallback if no constraint exists between pair
        if (x, y) in constraint_map:
            op, k = constraint_map[(x, y)]
        elif (y, x) in constraint_map:
            op, k = constraint_map[(y, x)]
        else:
            return True

        if op == ">":
            return abs(vx - vy) > k
        else:  # "="
            return abs(vx - vy) == k

    return CSP(variables, csp_domains, neighbors, constraint)
