from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
RAW, PROC, EXT, VIZ, REP, DOC = (ROOT / p for p in ["data/raw", "data/processed", "data/external", "visualizations", "reports", "documentation"])

def load_raw() -> dict:
    d = {n: pd.read_csv(RAW / f"{n}.csv") for n in ["hotels", "restaurants", "tourism_statistics", "property_prices"]}
    d["official"] = pd.read_csv(EXT / "official_statistics.csv")
    return d
