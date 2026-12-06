import pandas as pd
import gurobipy as gp
from gurobipy import GRB
from src.common import OUTPUTS, ensure_outputs, read_csv, solve_status

def solve_transformation(classification, recipes=None, capacity_factor=1.0):
    recipes=recipes if recipes is not None else read_csv("recipes.csv")
    raw=classification[classification.destination=="transformation"].groupby("product").quantity.sum().to_dict()
    rows=list(recipes.itertuples(index=False)); model=gp.Model("module_05_transformation"); model.Params.OutputFlag=0
    q=model.addVars(range(len(rows)),lb=0,vtype=GRB.CONTINUOUS,name="production")
    active=model.addVars(range(len(rows)),vtype=GRB.BINARY,name="line_active")
    for i,r in enumerate(rows):
        model.addConstr(float(r.raw_per_unit)*q[i] <= float(raw.get(r.product,0)))
        model.addConstr(q[i] <= float(r.max_production)*capacity_factor*active[i])
        model.addConstr(q[i] >= 0.001*active[i])
    model.setObjective(gp.quicksum((float(r.unit_revenue)-float(r.unit_cost))*q[i]-float(r.setup_cost)*active[i] for i,r in enumerate(rows)),GRB.MAXIMIZE)
    model.optimize(); status=solve_status(model)
    if status!="OPTIMAL": raise RuntimeError(f"Module 5 : {status}")
    result=pd.DataFrame([{"raw_product":r.product,"finished_product":r.finished_product,"quantity":q[i].X,"line_active":int(round(active[i].X)),"raw_consumed":float(r.raw_per_unit)*q[i].X} for i,r in enumerate(rows)])
    result=result[result.quantity>1e-7].reset_index(drop=True)
    ensure_outputs(); result.to_csv(OUTPUTS/"transformation_results.csv",index=False)
    return result,float(model.ObjVal)
