import pandas as pd
import gurobipy as gp
from gurobipy import GRB
from src.common import OUTPUTS, ensure_outputs, read_csv, solve_status

def solve_resources(production=None, resources=None, requirements=None, energy_cost_factor=1.0):
    resources=resources if resources is not None else read_csv("resources.csv")
    requirements=requirements if requirements is not None else read_csv("resource_requirements.csv")
    production_qty=float(production.quantity.sum()) if production is not None and not production.empty else 0.0
    rows=list(resources.itertuples(index=False)); model=gp.Model("module_08_resources"); model.Params.OutputFlag=0
    purchase=model.addVars(range(len(rows)),lb=0,vtype=GRB.CONTINUOUS,name="purchased")
    order=model.addVars(range(len(rows)),vtype=GRB.BINARY,name="order_activated")
    use=model.addVars(range(len(rows)),lb=0,vtype=GRB.CONTINUOUS,name="used")
    for i,r in enumerate(rows):
        req=requirements[(requirements.resource==r.resource)]
        per_unit=float(req.requirement_per_unit.sum()) if not req.empty else 0.0
        required=per_unit*production_qty
        model.addConstr(use[i]>=required)
        model.addConstr(use[i]<=float(r.initial_stock)+float(r.availability)+purchase[i])
        max_purchase=float(getattr(r,"max_purchase",r.availability))
        model.addConstr(purchase[i]<=max_purchase*order[i])
    model.setObjective(gp.quicksum(
        (float(r.unit_cost)*(energy_cost_factor if r.resource=="Electricity" else 1.0))*purchase[i]
        + float(getattr(r,"fixed_order_cost",0))*order[i]
        for i,r in enumerate(rows)),GRB.MINIMIZE)
    model.optimize(); status=solve_status(model)
    if status!="OPTIMAL": raise RuntimeError(f"Module 8 : {status}")
    result=pd.DataFrame([{"resource":r.resource,"initial_stock":r.initial_stock,"purchased":purchase[i].X,"order_activated":int(round(order[i].X)),"used":use[i].X,"remaining":float(r.initial_stock)+float(r.availability)+purchase[i].X-use[i].X} for i,r in enumerate(rows)])
    ensure_outputs(); result.to_csv(OUTPUTS/"resource_results.csv",index=False)
    return result,float(model.ObjVal)
