from ortools.linear_solver import pywraplp

def optimize_redistribution(facilities, distance_matrix, transport_cost_per_km=10):
    solver = pywraplp.Solver.CreateSolver('GLOP')
    if not solver:
        return None

    num_facilities = len(facilities)
    x = {}
    for i in range(num_facilities):
        for j in range(num_facilities):
            if i != j:
                x[i, j] = solver.NumVar(0, facilities[i]['surplus'], f'x_{i}_{j}')

    for j in range(num_facilities):
        if facilities[j]['deficit'] > 0:
            solver.Add(sum(x[i, j] for i in range(num_facilities) if i != j) >= facilities[j]['deficit'])

    objective = solver.Objective()
    for i in range(num_facilities):
        for j in range(num_facilities):
            if i != j:
                objective.SetCoefficient(x[i, j], distance_matrix[i][j] * transport_cost_per_km)
    objective.SetMinimization()

    status = solver.Solve()
    redistribution_plan = []
    if status == pywraplp.Solver.OPTIMAL:
        for i in range(num_facilities):
            for j in range(num_facilities):
                if i != j and x[i, j].solution_value() > 0:
                    redistribution_plan.append({
                        "from_facility": facilities[i]['id'],
                        "to_facility": facilities[j]['id'],
                        "quantity": x[i, j].solution_value()
                    })
    return redistribution_plan
