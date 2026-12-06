import pandas as pd
import gurobipy as gp
from gurobipy import GRB
from src.common import OUTPUTS, ensure_outputs, read_csv, solve_status

def solve_infrastructure(facilities=None, required_capacity=300.0, investment_budget=500.0, failed_facility=None):
    df=facilities if facilities is not None else read_csv("facilities.csv")
    rows=list(df.itertuples(index=False)); model=gp.Model("module_02_infrastructure"); model.Params.OutputFlag=0
    y=model.addVars(range(len(rows)),vtype=GRB.BINARY,name="open")
    for i,r in enumerate(rows):
        if failed_facility and r.facility==failed_facility: model.addConstr(y[i]==0)
    model.addConstr(gp.quicksum(float(r.fixed_cost)*y[i] for i,r in enumerate(rows))<=investment_budget)
    # Chaque famille d'infrastructure doit disposer d'une capacité minimale.
    # Cela évite qu'un site d'un type remplace artificiellement un autre type.
    for facility_type in ["collection", "cold_storage", "processing", "organic"]:
        indices=[i for i,r in enumerate(rows) if r.facility_type==facility_type]
        if indices:
            model.addConstr(gp.quicksum(float(rows[i].capacity)*y[i] for i in indices)>=50.0,
                            name=f"minimum_capacity_{facility_type}")
    model.addConstr(gp.quicksum(float(r.capacity)*y[i] for i,r in enumerate(rows))>=required_capacity)
    model.setObjective(gp.quicksum((float(r.fixed_cost)+float(r.variable_cost)*float(r.capacity))*y[i] for i,r in enumerate(rows)),GRB.MINIMIZE)
    model.optimize(); status=solve_status(model)
    if status!="OPTIMAL": raise RuntimeError(f"Module 2 : {status}; capacité demandée peut-être impossible.")
    result=pd.DataFrame([{"facility":r.facility,"facility_type":r.facility_type,"capacity":r.capacity,"opened":int(round(y[i].X))} for i,r in enumerate(rows)])
    ensure_outputs(); result.to_csv(OUTPUTS/"infrastructure_results.csv",index=False)
    # Capacités opérationnelles exportées pour les modules aval
    opened=result[result.opened==1]
    mapping={"redistribution":["collection","cold_storage"],
             "transformation":["processing"],
             "organic":["organic"]}
    caps=[]
    for dest,types in mapping.items():
        cap=opened.loc[opened.facility_type.isin(types),"capacity"].sum()
        caps.append({"destination":dest,"capacity":float(cap)})
    # Conserver compost/biogas du fichier de capacités métier
    old=read_csv("capacities.csv")
    for dest in ["compost","biogas"]:
        vals=old[old.destination==dest]
        caps.append({"destination":dest,"capacity":float(vals.capacity.iloc[0]) if not vals.empty else 100.0})
    pd.DataFrame(caps).to_csv(OUTPUTS/"operational_capacities.csv",index=False)
    return result,float(model.ObjVal)
