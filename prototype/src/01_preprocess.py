import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "processed"

ic50 = pd.read_csv(RAW / "gdsc_ic50_fake.csv")
thresholds = ic50.groupby("drug_id")["IC50"].median().rename("median_IC50")
ic50 = ic50.merge(thresholds, on="drug_id")
ic50["status"] = ic50.apply(
    lambda r: "Sensitive" if r["IC50"] < r["median_IC50"] else "Resistant", axis=1
)
OUT.mkdir(exist_ok=True)
ic50.to_csv(OUT / "ic50_with_status.csv", index=False)

print("IC50 data:", ic50.shape)
print(ic50["status"].value_counts())
print("Saved data/processed/ic50_with_status.csv")
