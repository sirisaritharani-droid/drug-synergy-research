import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed" / "integrated_dataset.csv"
REPORTS = ROOT / "ml" / "reports"

CAT = ["cell_norm", "d1_norm", "d2_norm"]
NUM = [
    "d1_LN_IC50", "d1_AUC", "d1_Z_SCORE",
    "d2_LN_IC50", "d2_AUC", "d2_Z_SCORE"
]

df = pd.read_csv(DATA, low_memory=False)
df["synergy_zip"] = pd.to_numeric(df["synergy_zip"], errors="coerce")
df[NUM] = df[NUM].apply(pd.to_numeric, errors="coerce")
df[NUM] = df[NUM].replace([np.inf, -np.inf], np.nan)
df = df.dropna(subset=["synergy_zip"]).copy()

for col in CAT:
    df[col] = df[col].fillna("__missing__").astype(str).str.strip()

df["drug_pair"] = df.apply(
    lambda r: tuple(sorted((r["d1_norm"], r["d2_norm"]))), axis=1
)

pairs = df["drug_pair"].unique()
train_pairs, test_pairs = train_test_split(
    pairs, test_size=0.2, random_state=42
)

train = df[df["drug_pair"].isin(train_pairs)].copy()
test = df[df["drug_pair"].isin(test_pairs)].copy()

X_test = test[CAT + NUM]
y_test = test["synergy_zip"]

preprocessor = ColumnTransformer([
    ("num", SimpleImputer(strategy="median"), NUM),
    ("cat", OneHotEncoder(handle_unknown="ignore"), CAT)
])

results = {}

for name, threshold in [
    ("all_training_records", None),
    ("training_zip_at_most_100", 100),
    ("training_zip_at_most_500", 500)
]:
    subset = train.copy()

    if threshold is not None:
        subset = subset[subset["synergy_zip"] <= threshold]

    model = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", RandomForestRegressor(
            n_estimators=300,
            max_depth=None,
            min_samples_split=5,
            min_samples_leaf=4,
            max_features="sqrt",
            random_state=42,
            n_jobs=-1
        ))
    ])

    model.fit(subset[CAT + NUM], subset["synergy_zip"])
    predictions = model.predict(X_test)

    results[name] = {
        "training_records": len(subset),
        "testing_records": len(test),
        "test_set_unchanged": True,
        "MAE": float(mean_absolute_error(y_test, predictions)),
        "RMSE": float(np.sqrt(mean_squared_error(y_test, predictions))),
        "R2": float(r2_score(y_test, predictions))
    }

    print(f"\n{name}")
    for key, value in results[name].items():
        print(f"{key}: {value}")

output = REPORTS / "outlier_sensitivity_results.json"
with open(output, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4)

print("\nAnalysis saved to:", output)
print("Original dataset and model files were not modified.")
