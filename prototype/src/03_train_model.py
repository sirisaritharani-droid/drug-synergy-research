import pandas as pd, numpy as np, joblib
from pathlib import Path
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

ROOT = Path(__file__).resolve().parents[1]
drugcomb = pd.read_csv(ROOT/"data/raw/drugcomb_synergy_fake.csv")
drs = pd.read_csv(ROOT/"data/processed/drug_resistance_signatures.csv")
genes = [c for c in drs.columns if c.startswith("GENE_")]

a = drs.rename(columns={g:f"A_{g}" for g in genes})
b = drs.rename(columns={g:f"B_{g}" for g in genes})

df = drugcomb.merge(a,left_on="drug_a",right_on="drug_id").drop(columns="drug_id")
df = df.merge(b,left_on="drug_b",right_on="drug_id").drop(columns="drug_id")

X = pd.get_dummies(df.drop(columns="synergy_score"), columns=["cell_line"])
X = X.drop(columns=["drug_a","drug_b"])
y = df["synergy_score"]

Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42)
model=RandomForestRegressor(n_estimators=250,max_depth=8,random_state=42)
model.fit(Xtr,ytr)
pred=model.predict(Xte)

mse=mean_squared_error(yte,pred)
rmse=np.sqrt(mse)
r2=r2_score(yte,pred)

print(f"MSE  = {mse:.4f}")
print(f"RMSE = {rmse:.4f}")
print(f"R2   = {r2:.4f}")

(ROOT/"results").mkdir(exist_ok=True)
pd.DataFrame({"actual_synergy":yte.values,"predicted_synergy":pred}).to_csv(ROOT/"results/predictions.csv",index=False)
joblib.dump(model,ROOT/"models/random_forest_drs.pkl")
print("Saved results/predictions.csv and models/random_forest_drs.pkl")
