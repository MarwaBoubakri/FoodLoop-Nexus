import pandas as pd
from src.common import RAW, SCENARIOS

def test_required_raw_files_exist():
    for name in ["surpluses.csv","beneficiaries.csv","processing.csv","capacities.csv","suppliers.csv","facilities.csv","recipes.csv","transport.csv","resources.csv","resource_requirements.csv"]:
        assert (RAW/name).exists(), name

def test_surplus_quantities_nonnegative():
    df=pd.read_csv(RAW/"surpluses.csv")
    assert (df.quantity>=0).all()

def test_scenario_files_are_json():
    assert (SCENARIOS/"scenario_base.json").exists()
