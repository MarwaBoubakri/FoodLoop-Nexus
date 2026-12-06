import pandas as pd
import gurobipy as gp
from gurobipy import GRB
from src.common import RAW, OUTPUTS, ensure_outputs, solve_status

def solve_redistribution(available_food, beneficiaries=None, demand_factor=1.0):
    beneficiaries = beneficiaries if beneficiaries is not None else pd.read_csv(RAW / "beneficiaries.csv")
    if demand_factor < 0:
        raise ValueError("demand_factor doit être positif ou nul.")

    available = (available_food[available_food["destination"] == "redistribution"]
                 .groupby("product")["quantity"].sum().to_dict())
    rows = beneficiaries.copy()
    rows["demand"] = rows["demand"].astype(float) * demand_factor
    pairs = list(zip(rows["beneficiary"], rows["product"]))
    demand = {(r.beneficiary, r.product): float(r.demand) for r in rows.itertuples()}
    priority = {(r.beneficiary, r.product): float(r.priority) for r in rows.itertuples()}
    beneficiaries_names = rows["beneficiary"].unique().tolist()
    products = rows["product"].unique().tolist()

    model = gp.Model("module_04_redistribution")
    model.Params.OutputFlag = 0
    alloc = model.addVars(pairs, lb=0, vtype=GRB.CONTINUOUS, name="allocated")
    unmet = model.addVars(pairs, lb=0, vtype=GRB.CONTINUOUS, name="unmet")

    for b, p in pairs:
        model.addConstr(alloc[b, p] + unmet[b, p] == demand[b, p],
                        name=f"demand_{b}_{p}")
    for p in products:
        model.addConstr(
            gp.quicksum(alloc[b, p] for b, pp in pairs if pp == p) <= float(available.get(p, 0)),
            name=f"availability_{p}"
        )

    # Une unité servie rapporte priority points ; une demande non satisfaite
    # est pénalisée davantage afin de favoriser la couverture des besoins.
    model.setObjective(
        gp.quicksum(priority[b, p] * alloc[b, p] - 2.0 * priority[b, p] * unmet[b, p]
                    for b, p in pairs),
        GRB.MAXIMIZE
    )
    model.optimize()
    status = solve_status(model)
    if status != "OPTIMAL":
        raise RuntimeError(f"Module 4 : résolution non optimale ({status}).")

    result = pd.DataFrame([
        {"beneficiary": b, "product": p, "demand": demand[b, p],
         "allocated": alloc[b, p].X, "unmet": unmet[b, p].X,
         "priority": priority[b, p]}
        for b, p in pairs
    ])
    ensure_outputs()
    result.to_csv(OUTPUTS / "redistribution_results.csv", index=False)
    total_demand = result["demand"].sum()
    satisfaction = 100 * result["allocated"].sum() / total_demand if total_demand else 100.0
    return result, float(model.ObjVal), satisfaction
