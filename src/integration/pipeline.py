import json
import pandas as pd
from src.common import SCENARIOS, RAW, OUTPUTS, ensure_outputs
from src.modules.module_01_sourcing import solve_sourcing
from src.modules.module_02_infrastructure import solve_infrastructure
from src.modules.module_03_classification import solve_classification
from src.modules.module_04_redistribution import solve_redistribution
from src.modules.module_05_transformation import solve_transformation
from src.modules.module_06_symbiosis import solve_symbiosis
from src.modules.module_07_logistics import solve_logistics
from src.modules.module_08_resources import solve_resources

def run_pipeline(scenario_file="scenario_base.json"):
    with open(SCENARIOS/scenario_file,encoding="utf-8") as f: s=json.load(f)
    summary=[]
    # M1 -> M3 : les quantités collectées remplacent les disponibilités théoriques.
    sourcing,obj=solve_sourcing(budget=500,availability_factor=float(s.get("surplus_availability_factor",1)))
    summary.append(("Module 1 - Approvisionnement",obj))
    # M2 -> M3 : les capacités des sites ouverts limitent les destinations.
    infrastructure,obj=solve_infrastructure(failed_facility=s.get("facility_failure"))
    summary.append(("Module 2 - Infrastructures",obj))
    surpluses=pd.read_csv(OUTPUTS/"available_surpluses.csv")
    capacities=pd.read_csv(OUTPUTS/"operational_capacities.csv")
    classification,obj3=solve_classification(surpluses=surpluses,capacities=capacities,availability_factor=1.0)
    summary.append(("Module 3 - Classification",obj3))
    # M3 -> M4 : seules les quantités orientées vers la redistribution sont envoyées.
    redistribution,obj4,satisfaction=solve_redistribution(classification,demand_factor=float(s.get("redistribution_demand_factor",1)))
    summary.append(("Module 4 - Redistribution",obj4))
    # M3 -> M5 : la transformation consomme les matières premières affectées.
    transformation,obj5=solve_transformation(classification,capacity_factor=float(s.get("processing_capacity_factor",1)))
    summary.append(("Module 5 - Transformation",obj5))
    # M3 + M5 -> M6 : résidus classés organiques + sous-produits de transformation.
    organic_input=classification[classification.destination=="organic"][["product","destination","quantity"]].copy()
    if not transformation.empty:
        byproducts=transformation[["raw_product","raw_consumed"]].copy()
        byproducts.columns=["product","quantity"]
        byproducts["quantity"] *= 0.10  # hypothèse provisoire de 10% de résidus
        byproducts["destination"]="organic"
        organic_input=pd.concat([organic_input,byproducts],ignore_index=True)
    symbiosis,obj6,energy=solve_symbiosis(organic_input,capacity_factor=float(s.get("processing_capacity_factor",1)))
    summary.append(("Module 6 - Symbiose",obj6))
    # M4 -> M7 : construction des demandes de transport à partir des allocations décidées.
    route_distances={"Association_A":8,"Association_B":12,"School_C":6}
    transport_rows=[]
    for r in redistribution.itertuples(index=False):
        if r.allocated>1e-7:
            transport_rows.append({"origin":"Central","destination":r.beneficiary,"product":r.product,
                "demand":float(r.allocated),"distance_km":route_distances.get(r.beneficiary,10),
                "vehicle_capacity":100,"cost_per_km":1.1,"available_vehicles":3})
    transport_df=pd.DataFrame(transport_rows,columns=["origin","destination","product","demand","distance_km","vehicle_capacity","cost_per_km","available_vehicles"])
    logistics,obj7=solve_logistics(transport=transport_df,cost_factor=float(s.get("transport_cost_factor",1)))
    summary.append(("Module 7 - Logistique",obj7))
    # M5 + M7 -> M8 : ressources pour la production; logistique disponible pour analyse aval.
    resources,obj8=solve_resources(transformation,energy_cost_factor=float(s.get("energy_cost_factor",1)))
    summary.append(("Module 8 - Ressources",obj8))
    ensure_outputs()
    result=pd.DataFrame(summary,columns=["module","objective_value"])
    result.to_csv(OUTPUTS/"summary.csv",index=False)
    with open(OUTPUTS/"kpis.json","w",encoding="utf-8") as f:
        json.dump({"scenario":s.get("scenario_name",scenario_file),"redistribution_satisfaction_percent":satisfaction,
                   "biogas_output_proxy":energy,"transported_quantity":float(logistics.delivered.sum()) if not logistics.empty else 0.0},f,indent=2)
    return result

