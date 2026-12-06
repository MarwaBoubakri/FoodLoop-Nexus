import pandas as pd
from src.common import RAW, PROCESSED

def load_and_validate_csv(filename, required_columns):
    path=RAW/filename
    df=pd.read_csv(path)
    missing=set(required_columns)-set(df.columns)
    if missing: raise ValueError(f"Colonnes manquantes dans {filename}: {sorted(missing)}")
    if df.empty: raise ValueError(f"Le fichier {filename} est vide.")
    PROCESSED.mkdir(parents=True,exist_ok=True)
    df.to_csv(PROCESSED/filename,index=False)
    return df
