import pandas as pd
import gurobipy as gp
from gurobipy import GRB
from src.common import RAW, OUTPUTS, ensure_outputs, read_csv, solve_status

def solve_sourcing(suppliers=None, budget=500.0, availability_factor=1.0):
    df = suppliers if suppliers is not None else read_csv("suppliers.csv")
    rows = list(df.itertuples(index=False))
    model = gp.Model("module_01_sourcing"); model.Params.OutputFlag = 0
    keys = list(range(len(rows)))
    take = model.addVars(keys, lb=0, vtype=GRB.CONTINUOUS, name="quantity")
    selected = model.addVars(keys, vtype=GRB.BINARY, name="supplier_selected")
    for i,r in enumerate(rows):
        model.addConstr(take[i] <= float(r.available_quantity)*availability_factor*selected[i])
        model.addConstr(take[i] >= min(1.0,float(r.available_quantity))*selected[i])
        if int(r.quality_ok) != 1: model.addConstr(take[i] == 0)
    model.addConstr(gp.quicksum(float(r.unit_cost)*take[i]+float(r.fixed_cost)*selected[i] for i,r in enumerate(rows)) <= budget)
    model.setObjective(gp.quicksum((5.0-float(r.unit_cost))*take[i]-float(r.fixed_cost)*selected[i] for i,r in enumerate(rows)), GRB.MAXIMIZE)
    model.optimize(); status=solve_status(model)
    if status != "OPTIMAL": raise RuntimeError(f"Module 1 : {status}")
    result=pd.DataFrame([{"supplier":r.supplier,"product":r.product,"period":r.period,"quantity":take[i].X,"unit_cost":r.unit_cost} for i,r in enumerate(rows) if take[i].X>1e-7])
    ensure_outputs(); result.to_csv(OUTPUTS/"sourcing_results.csv",index=False)
    # Agrégation vers le format d'entrée du module 3
    aggregate=result.groupby("product",as_index=False)["quantity"].sum()
    base=read_csv("surpluses.csv").drop(columns=["quantity"],errors="ignore")
    merged=base.merge(aggregate,on="product",how="left").fillna({"quantity":0})
    merged.to_csv(OUTPUTS/"available_surpluses.csv",index=False)
    return result,float(model.ObjVal)
