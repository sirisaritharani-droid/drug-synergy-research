import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"

ic50 = pd.read_csv(PROCESSED / "ic50_with_status.csv")
expr = pd.read_csv(RAW / "lincs_gene_expression_fake.csv")
genes = [c for c in expr.columns if c.startswith("GENE_")]

m = expr.merge(ic50[["drug_id","cell_line","status"]], on=["drug_id","cell_line"])
rows = []

for drug in m.drug_id.unique():
    part = m[m.drug_id == drug]
    s = part[part.status == "Sensitive"][genes]
    r = part[part.status == "Resistant"][genes]
    if len(s) and len(r):
        row = {"drug_id": drug}
        row.update((r.mean() - s.mean()).to_dict())
        rows.append(row)

drs = pd.DataFrame(rows)
drs.to_csv(PROCESSED / "drug_resistance_signatures.csv", index=False)
print("DRS shape:", drs.shape)
print(drs.head())
print("Saved data/processed/drug_resistance_signatures.csv")
