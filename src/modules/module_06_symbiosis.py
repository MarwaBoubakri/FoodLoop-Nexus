import pandas as pd
import gurobipy as gp
from gurobipy import GRB
from src.common import RAW, OUTPUTS, ensure_outputs, solve_status

PROCESSES = ["compost", "biogas"]

def solve_symbiosis(organic_food, processing=None, capacities=None, capacity_factor=1.0):
    processing = processing if processing is not None else pd.read_csv(RAW / "processing.csv")
    capacities = capacities if capacities is not None else pd.read_csv(RAW / "capacities.csv")
    if capacity_factor < 0:
        raise ValueError("capacity_factor doit être positif ou nul.")

    available = (organic_food[organic_food["destination"] == "organic"]
                 .groupby("product")["quantity"].sum().to_dict())
    products = list(available.keys())
    proc = processing.set_index(["product", "process"]).to_dict("index")
    cap = dict(zip(capacities["destination"], capacities["capacity"]))
    model = gp.Model("module_06_symbiosis")
    model.Params.OutputFlag = 0

    q = model.addVars(products, PROCESSES, lb=0, vtype=GRB.CONTINUOUS, name="processed")
    for p in products:
        model.addConstr(gp.quicksum(q[p, k] for k in PROCESSES) <= float(available[p]),
                        name=f"organic_supply_{p}")

    for k in PROCESSES:
        model.addConstr(gp.quicksum(q[p, k] for p in products)
                        <= float(cap[k]) * capacity_factor, name=f"capacity_{k}")

    model.setObjective(gp.quicksum(
        (float(proc[p, k]["output_yield"]) * float(proc[p, k]["unit_value"])
         - float(proc[p, k]["unit_cost"])) * q[p, k]
        for p in products for k in PROCESSES
    ), GRB.MAXIMIZE)
    model.optimize()
    status = solve_status(model)
    if status != "OPTIMAL":
        raise RuntimeError(f"Module 6 : résolution non optimale ({status}).")

    result = pd.DataFrame([
        {"product": p, "process": k, "input_quantity": q[p, k].X,
         "output_yield": float(proc[p, k]["output_yield"]),
         "output_quantity": q[p, k].X * float(proc[p, k]["output_yield"]),
         "unit_cost": float(proc[p, k]["unit_cost"]),
         "unit_value": float(proc[p, k]["unit_value"])}
        for p in products for k in PROCESSES
    ])
    result = result[result["input_quantity"] > 1e-7].reset_index(drop=True)
    ensure_outputs()
    result.to_csv(OUTPUTS / "symbiosis_results.csv", index=False)
    total_biogas_feed = result.loc[result["process"] == "biogas", "input_quantity"].sum()
    energy_proxy = result.loc[result["process"] == "biogas", "output_quantity"].sum()
    return result, float(model.ObjVal), float(energy_proxy)
