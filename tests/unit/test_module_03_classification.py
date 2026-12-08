import json

import pandas as pd
import pytest

from src.common import RAW, SCENARIOS
from src.modules.module_03_classification import DESTINATIONS, solve_classification, validate_classification_inputs


def inputs():
    return pd.read_csv(RAW / "surpluses.csv"), pd.read_csv(RAW / "capacities.csv")


@pytest.mark.parametrize(
    "scenario_file,expected_unassigned,delay",
    [
        ("scenario_base.json", 0.0, 0.0),
        ("scenario_classification_capacity_minus_25.json", 42.5, 0.0),
        ("scenario_collection_delay_2_days.json", 0.0, 2.0),
    ],
)
def test_classification_scenarios_conserve_supply_and_respect_capacities(scenario_file, expected_unassigned, delay):
    surplus, capacities = inputs()
    scenario = json.loads((SCENARIOS / scenario_file).read_text(encoding="utf-8"))
    result, _ = solve_classification(
        surplus,
        capacities,
        availability_factor=scenario.get("surplus_availability_factor", 1.0),
        capacity_factor=scenario.get("classification_capacity_factor", 1.0),
        handling_cost_factor=scenario.get("classification_handling_cost_factor", 1.0),
        collection_delay_days=delay,
        solver_backend="scipy",
    )
    expected_supply = surplus.set_index("product").quantity * scenario.get("surplus_availability_factor", 1.0)
    actual = result.groupby("product").quantity.sum().reindex(expected_supply.index, fill_value=0)
    assert actual.to_dict() == pytest.approx(expected_supply.to_dict())
    assert result.loc[result.destination == "unassigned", "quantity"].sum() == pytest.approx(expected_unassigned)
    for destination in DESTINATIONS:
        assigned = result.loc[result.destination == destination, "quantity"].sum()
        capacity = float(capacities.set_index("destination").loc[destination, "capacity"])
        assert assigned <= capacity * scenario.get("classification_capacity_factor", 1.0) + 1e-7
    if delay:
        assert not ((result.product == "Tomatoes") & (result.destination == "redistribution")).any()


def test_input_validation_rejects_duplicate_products():
    surplus, capacities = inputs()
    surplus = pd.concat([surplus, surplus.iloc[[0]]], ignore_index=True)
    with pytest.raises(ValueError, match="une seule ligne par produit"):
        validate_classification_inputs(surplus, capacities)


def test_input_validation_rejects_missing_destination_capacity():
    surplus, capacities = inputs()
    capacities = capacities[capacities.destination != "organic"]
    with pytest.raises(ValueError, match="Capacités manquantes"):
        validate_classification_inputs(surplus, capacities)


def test_negative_capacity_factor_is_rejected():
    surplus, capacities = inputs()
    with pytest.raises(ValueError, match="capacity_factor"):
        solve_classification(surplus, capacities, capacity_factor=-0.1, solver_backend="scipy")


def test_redistribution_is_bounded_by_module_4_demand():
    surplus, capacities = inputs()
    capacities.loc[capacities.destination == "redistribution", "capacity"] = 400.0
    beneficiaries = pd.read_csv(RAW / "beneficiaries.csv")
    demand_factor = 0.7
    demand = (beneficiaries.assign(demand=beneficiaries.demand * demand_factor)
              .groupby("product").demand.sum().to_dict())
    result, _ = solve_classification(surplus, capacities, redistribution_demand=demand, solver_backend="scipy")
    redistributed = result[result.destination == "redistribution"].groupby("product").quantity.sum().to_dict()
    assert sum(redistributed.values()) == pytest.approx(sum(demand.values()))
    for product, quantity in redistributed.items():
        assert quantity <= demand[product] + 1e-7
