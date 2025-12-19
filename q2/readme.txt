1. Modelling the problem as a CSP problem.

    DISCLAIMER: the solution did not solve it exactly as a CSP problem, more like an optimization problem with b&b.

    In CSP terms, we would have the variables be X_i in {0, 1}, i = 1, ... ,M.
    Where X_i = 1 means pairing P_i is selected, and X_i = 0 means it is not selected.
    Obviously then D(X_i) = {0, 1}
    So now for each flight f ε F, we have
    Σ_i:fεPi ( X_i = 1) meaning each flight is only assigned
    to exactly one pairing, no flight is left uncovered or assigned twice.
    We want to minimize the cost, so we take the objective function

    Σ_i=1..M (C_i * X_i) and try to find min.


    2. How we solved the problem:
    instead of explicitly representing the binary variables X_i ,
    the search state is defined by the set of remaining uncovered flights
    , the selected pairs, up until "now" and the total cost.

    We use DFS in combination with branch and bound and for each step in the process
    we select an uncovered flight, try all the pairings that cover it and recurse to cover the remaining flights.

    We prune the branches when the branch minimum possible cost exceeds
    the current best solution.

    The pruning strategy is as follows: we compute a lower  bound
    for each node. For the remaining flights, we estimate the minimum additional cost and if :

    (current cost + lower bound >= best cost) then the branch is pruned.
    This speeds up the solution a lot, especially for larger instances of the problem.
