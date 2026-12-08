"""PL d'affectation des surplus vers leurs destinations de valorisation."""

from __future__ import annotations

import math

import pandas as pd

from src.common import RAW, OUTPUTS, ensure_outputs

DESTINATIONS = ("redistribution", "transformation", "organic")
VALUE_COLUMNS = {d: f"value_{d}" for d in DESTINATIONS}
ELIGIBILITY_COLUMNS = {d: f"eligible_{d}" for d in DESTINATIONS}
COST_COLUMNS = {d: f"handling_cost_{d}" for d in DESTINATIONS}
DEFAULT_MIN_SHELF_LIFE = {"redistribution": 2.0, "transformation": 0.0, "organic": 0.0}
WASTE_PENALTY = 0.25


def validate_classification_inputs(surpluses: pd.DataFrame, capacities: pd.DataFrame) -> None:
    """Validate the CSV contract before constructing the optimization model."""
    required = {"product", "quantity", "remaining_shelf_life_days", *VALUE_COLUMNS.values(), *ELIGIBILITY_COLUMNS.values()}
    missing = required - set(surpluses.columns)
    if missing:
        raise ValueError(f"Surpluses: colonnes manquantes : {', '.join(sorted(missing))}")
    missing = {"destination", "capacity"} - set(capacities.columns)
    if missing:
        raise ValueError(f"Capacités: colonnes manquantes : {', '.join(sorted(missing))}")
    if surpluses.empty:
        raise ValueError("La table des surplus est vide.")
    if surpluses["product"].isna().any() or (surpluses["product"].astype(str).str.strip() == "").any():
        raise ValueError("Chaque surplus doit avoir un nom de produit.")
    if surpluses["product"].duplicated().any():
        raise ValueError("La table des surplus doit contenir une seule ligne par produit.")
    if capacities["destination"].duplicated().any():
        raise ValueError("La table des capacités doit contenir une seule ligne par destination.")
    missing_destinations = set(DESTINATIONS) - set(capacities["destination"])
    if missing_destinations:
        raise ValueError(f"Capacités manquantes pour : {', '.join(sorted(missing_destinations))}")

    numeric = ["quantity", "remaining_shelf_life_days", *VALUE_COLUMNS.values(), *ELIGIBILITY_COLUMNS.values()]
    numeric += [c for c in COST_COLUMNS.values() if c in surpluses]
    for column in numeric:
        values = pd.to_numeric(surpluses[column], errors="coerce")
        if values.isna().any() or not values.map(math.isfinite).all():
            raise ValueError(f"Surpluses: valeurs numériques invalides dans '{column}'.")
        if column in ("quantity", "remaining_shelf_life_days", *COST_COLUMNS.values()) and (values < 0).any():
            raise ValueError(f"Surpluses: '{column}' ne peut pas être négatif.")
    for column in VALUE_COLUMNS.values():
        if (pd.to_numeric(surpluses[column]) < 0).any():
            raise ValueError(f"Surpluses: '{column}' ne peut pas être négatif.")
    for column in ELIGIBILITY_COLUMNS.values():
        if not pd.to_numeric(surpluses[column]).isin([0, 1]).all():
            raise ValueError(f"Surpluses: '{column}' doit contenir uniquement 0 ou 1.")
    caps = pd.to_numeric(capacities.set_index("destination").loc[list(DESTINATIONS), "capacity"], errors="coerce")
    if caps.isna().any() or not caps.map(math.isfinite).all() or (caps < 0).any():
        raise ValueError("Les capacités doivent être des nombres finis positifs ou nuls.")


def solve_classification(
    surpluses=None,
    capacities=None,
    availability_factor=1.0,
    capacity_factor=1.0,
    handling_cost_factor=1.0,
    collection_delay_days=0.0,
    solver_backend="auto",
    redistribution_demand=None,
):
    """Maximize net recovery value subject to supply, eligibility and capacity.

    Any quantity not allocated to a valid destination is recorded as
    ``unassigned`` and receives a small penalty in the objective. The optional
    SciPy backend keeps this continuous LP runnable in development environments
    without a Gurobi installation; Gurobi remains the preferred project solver.
    """
    surpluses = surpluses.copy() if surpluses is not None else pd.read_csv(RAW / "surpluses.csv")
    capacities = capacities.copy() if capacities is not None else pd.read_csv(RAW / "capacities.csv")
    for name, value in (("availability_factor", availability_factor), ("capacity_factor", capacity_factor), ("handling_cost_factor", handling_cost_factor), ("collection_delay_days", collection_delay_days)):
        if not math.isfinite(float(value)) or float(value) < 0:
            raise ValueError(f"{name} doit être un nombre fini positif ou nul.")
    if solver_backend not in {"auto", "gurobi", "scipy"}:
        raise ValueError("solver_backend doit valoir 'auto', 'gurobi' ou 'scipy'.")
    demand_limit = None
    if redistribution_demand is not None:
        demand_limit = {}
        for product, value in redistribution_demand.items():
            quantity = float(value)
            if not math.isfinite(quantity) or quantity < 0:
                raise ValueError("La demande de redistribution doit contenir des nombres finis positifs ou nuls.")
            demand_limit[str(product)] = quantity
    for destination, column in COST_COLUMNS.items():
        if column not in surpluses:
            surpluses[column] = 0.0
    validate_classification_inputs(surpluses, capacities)

    products = surpluses["product"].astype(str).tolist()
    rows = surpluses.set_index("product").to_dict("index")
    raw_caps = capacities.set_index("destination")["capacity"].astype(float).to_dict()
    cap = {d: raw_caps[d] * float(capacity_factor) for d in DESTINATIONS}
    available = {p: float(rows[p]["quantity"]) * float(availability_factor) for p in products}
    eligible = {}
    net_value = {}
    for p in products:
        for d in DESTINATIONS:
            eligible[p, d] = (
                int(rows[p][ELIGIBILITY_COLUMNS[d]]) == 1
                and max(0.0, float(rows[p]["remaining_shelf_life_days"]) - float(collection_delay_days)) >= DEFAULT_MIN_SHELF_LIFE[d]
            )
            net_value[p, d] = float(rows[p][VALUE_COLUMNS[d]]) - float(rows[p][COST_COLUMNS[d]]) * float(handling_cost_factor)

    gurobi_error = None
    if solver_backend != "scipy":
        try:
            import gurobipy as gp
            from gurobipy import GRB

            model = gp.Model("module_03_classification")
            model.Params.OutputFlag = 0
            x = model.addVars(products, DESTINATIONS, lb=0.0, vtype=GRB.CONTINUOUS, name="allocated")
            unassigned = model.addVars(products, lb=0.0, vtype=GRB.CONTINUOUS, name="unassigned")
            for p in products:
                model.addConstr(gp.quicksum(x[p, d] for d in DESTINATIONS) + unassigned[p] == available[p], name=f"supply_balance_{p}")
                for d in DESTINATIONS:
                    if not eligible[p, d]:
                        model.addConstr(x[p, d] == 0.0, name=f"ineligible_{p}_{d}")
            for d in DESTINATIONS:
                model.addConstr(gp.quicksum(x[p, d] for p in products) <= cap[d], name=f"capacity_{d}")
            if demand_limit is not None:
                for p in products:
                    model.addConstr(x[p, "redistribution"] <= demand_limit.get(p, 0.0), name=f"redistribution_demand_{p}")
            model.setObjective(
                gp.quicksum(net_value[p, d] * x[p, d] for p in products for d in DESTINATIONS)
                - WASTE_PENALTY * gp.quicksum(unassigned[p] for p in products),
                GRB.MAXIMIZE,
            )
            model.optimize()
            if model.Status != GRB.OPTIMAL:
                raise RuntimeError(f"Module 3 : résolution non optimale (statut {model.Status}).")
            allocated = {(p, d): float(x[p, d].X) for p in products for d in DESTINATIONS}
            left = {p: float(unassigned[p].X) for p in products}
            objective = float(model.ObjVal)
            solver = "Gurobi"
        except ImportError as exc:
            if solver_backend == "gurobi":
                raise RuntimeError("Module 3: gurobipy n'est pas installé.") from exc
            gurobi_error = exc
    else:
        gurobi_error = ImportError("Solveur SciPy demandé pour ce calcul.")
    if gurobi_error is not None:
        try:
            from scipy.optimize import linprog
        except ImportError as exc:
            raise RuntimeError("Module 3: installez gurobipy (solveur du projet) ou scipy pour le solveur de secours.") from exc
        variables = [(p, d) for p in products for d in DESTINATIONS] + [(p, "unassigned") for p in products]
        index = {key: i for i, key in enumerate(variables)}
        c = [-net_value[p, d] for p, d in variables if d != "unassigned"] + [WASTE_PENALTY] * len(products)
        a_ub, b_ub = [], []
        for d in DESTINATIONS:
            constraint = [1.0 if key[1] == d else 0.0 for key in variables]
            a_ub.append(constraint); b_ub.append(cap[d])
        a_eq, b_eq = [], []
        for p in products:
            a_eq.append([1.0 if key[0] == p else 0.0 for key in variables])
            b_eq.append(available[p])
        bounds = []
        for p, d in variables:
            if d == "unassigned":
                bounds.append((0.0, None))
            elif not eligible[p, d]:
                bounds.append((0.0, 0.0))
            elif d == "redistribution" and demand_limit is not None:
                bounds.append((0.0, demand_limit.get(p, 0.0)))
            else:
                bounds.append((0.0, None))
        solved = linprog(c, A_ub=a_ub, b_ub=b_ub, A_eq=a_eq, b_eq=b_eq, bounds=bounds, method="highs")
        if not solved.success:
            raise RuntimeError(f"Module 3 : résolution non optimale ({solved.message}).")
        allocated = {(p, d): float(solved.x[index[p, d]]) for p in products for d in DESTINATIONS}
        left = {p: float(solved.x[index[p, "unassigned"]]) for p in products}
        objective = float(-solved.fun)
        solver = "SciPy/HiGHS (solveur de secours/local)"

    result_rows = []
    for p in products:
        for d in DESTINATIONS:
            quantity = allocated[p, d]
            if quantity > 1e-7:
                result_rows.append({"product": p, "destination": d, "quantity": quantity, "net_value_per_unit": net_value[p, d]})
        if left[p] > 1e-7:
            result_rows.append({"product": p, "destination": "unassigned", "quantity": left[p], "net_value_per_unit": -WASTE_PENALTY})
    result = pd.DataFrame(result_rows, columns=["product", "destination", "quantity", "net_value_per_unit"])
    ensure_outputs()
    result.to_csv(OUTPUTS / "classification_results.csv", index=False)
    metrics = {
        "scenario": "classification",
        "objective_value": objective,
        "total_available": sum(available.values()),
        "total_assigned": sum(allocated.values()),
        "total_unassigned": sum(left.values()),
        "solver": solver,
    }
    pd.DataFrame([metrics]).to_csv(OUTPUTS / "classification_kpis.csv", index=False)
    return result, objective
