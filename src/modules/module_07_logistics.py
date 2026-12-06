import pandas as pd
import gurobipy as gp
from gurobipy import GRB
from src.common import OUTPUTS, ensure_outputs, read_csv, solve_status

def solve_logistics(transport=None, cost_factor=1.0):
    df=transport if transport is not None else read_csv("transport.csv")
    rows=list(df.itertuples(index=False)); model=gp.Model("module_07_logistics"); model.Params.OutputFlag=0
    delivered=model.addVars(range(len(rows)),lb=0,vtype=GRB.CONTINUOUS,name="delivered")
    trips=model.addVars(range(len(rows)),vtype=GRB.INTEGER,name="trips")
    for i,r in enumerate(rows):
        model.addConstr(delivered[i] <= float(r.demand))
        model.addConstr(delivered[i] <= float(r.vehicle_capacity)*trips[i])
        model.addConstr(trips[i] <= int(r.available_vehicles))
    model.setObjective(gp.quicksum(float(r.distance_km)*float(r.cost_per_km)*cost_factor*trips[i] + 100.0*(float(r.demand)-delivered[i]) for i,r in enumerate(rows)),GRB.MINIMIZE)
    model.optimize(); status=solve_status(model)
    if status!="OPTIMAL": raise RuntimeError(f"Module 7 : {status}")
    result=pd.DataFrame([{"origin":r.origin,"destination":r.destination,"product":r.product,"demand":r.demand,"delivered":delivered[i].X,"trips":int(round(trips[i].X)),"distance_km":r.distance_km,"transport_cost":float(r.distance_km)*float(r.cost_per_km)*cost_factor*trips[i].X} for i,r in enumerate(rows)])
    ensure_outputs(); result.to_csv(OUTPUTS/"logistics_results.csv",index=False)
    return result,float(model.ObjVal)
