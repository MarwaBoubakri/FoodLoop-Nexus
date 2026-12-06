import pandas as pd
import gurobipy as gp
from gurobipy import GRB
from src.common import RAW, OUTPUTS, ensure_outputs, solve_status

DESTINATIONS = ["redistribution", "transformation", "organic"]

def solve_classification(surpluses=None, capacities=None, availability_factor=1.0):
    surpluses = surpluses if surpluses is not None else pd.read_csv(RAW / "surpluses.csv")
    capacities = capacities if capacities is not None else pd.read_csv(RAW / "capacities.csv")
    if availability_factor < 0:
        raise ValueError("availability_factor doit être positif ou nul.")

    products = surpluses["product"].tolist()
    cap = dict(zip(capacities["destination"], capacities["capacity"]))
    model = gp.Model("module_03_classification")
    model.Params.OutputFlag = 0

    x = model.addVars(products, DESTINATIONS, lb=0, vtype=GRB.CONTINUOUS, name="q")
    value_cols = {
        "redistribution": "value_redistribution",
        "transformation": "value_transformation",
        "organic": "value_organic",
    }
    eligible_cols = {
        "redistribution": "eligible_redistribution",
        "transformation": "eligible_transformation",
        "organic": "eligible_organic",
    }
    row = surpluses.set_index("product").to_dict("index")

    for p in products:
        available = float(row[p]["quantity"]) * availability_factor
        model.addConstr(gp.quicksum(x[p, d] for d in DESTINATIONS) <= available,
                        name=f"supply_{p}")
        for d in DESTINATIONS:
            if int(row[p][eligible_cols[d]]) != 1:
                model.addConstr(x[p, d] == 0, name=f"ineligible_{p}_{d}")

    for d in DESTINATIONS:
        model.addConstr(gp.quicksum(x[p, d] for p in products) <= float(cap[d]),
                        name=f"capacity_{d}")

    model.setObjective(
        gp.quicksum(float(row[p][value_cols[d]]) * x[p, d]
                    for p in products for d in DESTINATIONS),
        GRB.MAXIMIZE
    )
    model.optimize()
    status = solve_status(model)
    if status != "OPTIMAL":
        raise RuntimeError(f"Module 3 : résolution non optimale ({status}).")

    result = pd.DataFrame([
        {"product": p, "destination": d, "quantity": x[p, d].X}
        for p in products for d in DESTINATIONS
    ])
    result = result[result["quantity"] > 1e-7].reset_index(drop=True)
    ensure_outputs()
    result.to_csv(OUTPUTS / "classification_results.csv", index=False)
    return result, float(model.ObjVal)
