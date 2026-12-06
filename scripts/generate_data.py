"""Génération facultative de données synthétiques reproductibles."""
from pathlib import Path
import pandas as pd
from src.common import RAW

def main():
    RAW.mkdir(parents=True,exist_ok=True)
    # Les CSV fournis dans data/raw constituent le jeu de démonstration initial.
    for name in ["surpluses.csv","suppliers.csv","beneficiaries.csv"]:
        path=RAW/name
        if not path.exists(): raise FileNotFoundError(path)
        print(f"Données disponibles : {path}")

if __name__=="__main__": main()
