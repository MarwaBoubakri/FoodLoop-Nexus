from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RAW = DATA / "raw"
PROCESSED = DATA / "processed"
SCENARIOS = DATA / "scenarios"
OUTPUTS = ROOT / "outputs"

def ensure_outputs():
    OUTPUTS.mkdir(parents=True, exist_ok=True)

def read_csv(name, folder=RAW):
    path = folder / name
    if not path.exists():
        raise FileNotFoundError(f"Fichier de données introuvable : {path}")
    return pd.read_csv(path)

def require_gurobi():
    try:
        import gurobipy  # noqa: F401
    except ImportError as exc:
        raise RuntimeError("gurobipy absent. Installez Gurobi, sa licence, puis les dépendances.") from exc

def solve_status(model):
    import gurobipy as gp
    if model.Status == gp.GRB.OPTIMAL: return "OPTIMAL"
    if model.Status == gp.GRB.INFEASIBLE: return "INFEASIBLE"
    if model.Status == gp.GRB.UNBOUNDED: return "UNBOUNDED"
    return f"STATUS_{model.Status}"
