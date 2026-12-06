from src.common import ROOT, RAW, SCENARIOS

def test_all_eight_module_files_exist():
    files=list((ROOT / "src" / "modules").glob("module_*.py"))
    assert len(files) == 8

def test_pipeline_and_scenario_are_present():
    assert (ROOT / "src" / "integration" / "pipeline.py").exists()
    assert (SCENARIOS / "scenario_base.json").exists()
    assert (RAW / "suppliers.csv").exists()
