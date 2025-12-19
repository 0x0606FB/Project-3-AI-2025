# parser.py
import os

INSTANCES_DIR = "instances"

def parse_instance(instance_id):
    """
    instance_id examples:
    "3-f10"
    "7-w1-f4"
    "14-f27"
    """

    def path(prefix):
        filename = f"{prefix}{instance_id}.txt"
        full_path = os.path.join(INSTANCES_DIR, filename)
        if not os.path.exists(full_path):
            raise FileNotFoundError(f"Missing file: {full_path}")
        return full_path

    var_file = path("var")
    dom_file = path("dom")
    ctr_file = path("ctr")

    # ---------- VAR ----------
    with open(var_file) as f:
        lines = f.readlines()

    n_vars = int(lines[0])
    var_domains = {}
    for line in lines[1:]:
        v, d = map(int, line.split())
        var_domains[v] = d

    # ---------- DOM ----------
    with open(dom_file) as f:
        lines = f.readlines()

    n_domains = int(lines[0])
    domains = {}
    for line in lines[1:]:
        parts = list(map(int, line.split()))
        dom_id = parts[0]
        size = parts[1]
        values = parts[2:]
        if size != len(values):
            raise ValueError(f"Domain size mismatch in dom{instance_id}")
        domains[dom_id] = values

    # ---------- CTR ----------
    with open(ctr_file) as f:
        lines = f.readlines()

    constraints = []
    for line in lines[1:]:
        x, y, op, k = line.split()
        constraints.append((int(x), int(y), op, int(k)))

    return n_vars, var_domains, domains, constraints
