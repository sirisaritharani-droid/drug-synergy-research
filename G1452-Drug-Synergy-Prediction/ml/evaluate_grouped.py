import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import pearsonr
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "processed" / "integrated_dataset.csv"
REPORT_DIR = ROOT / "ml" / "reports"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

CATEGORICAL = ["cell_norm", "d1_norm", "d2_norm"]
NUMERICAL = [
    "d1_LN_IC50", "d1_AUC", "d1_Z_SCORE",
    "d2_LN_IC50", "d2_AUC", "d2_Z_SCORE"
]
TARGET = "synergy_zip"

print("Loading real integrated dataset...")
df = pd.read_csv(DATA_PATH, low_memory=False)

required = CATEGORICAL + NUMERICAL + [TARGET]
missing_columns = [c for c in required if c not in df.columns]
if missing_columns:
    raise ValueError(f"Missing required columns: {missing_columns}")

df[TARGET] = pd.to_numeric(df[TARGET], errors="coerce")
df[NUMERICAL] = df[NUMERICAL].apply(pd.to_numeric, errors="coerce")
df[NUMERICAL] = df[NUMERICAL].replace([np.inf, -np.inf], np.nan)
df = df.dropna(subset=[TARGET]).copy()

for col in CATEGORICAL:
    df[col] = df[col].fillna("__missing__").astype(str).str.strip()

# Treat A+B and B+A as the same drug pair.
df["drug_pair"] = df.apply(
    lambda r: tuple(sorted((r["d1_norm"], r["d2_norm"]))),
    axis=1
)

unique_pairs = df["drug_pair"].unique()
pairs_train, pairs_test = train_test_split(
    unique_pairs, test_size=0.2, random_state=42
)

train_mask = df["drug_pair"].isin(pairs_train)
test_mask = df["drug_pair"].isin(pairs_test)

# Create categorical features consistently for both partitions.
categorical_encoded = pd.get_dummies(
    df[CATEGORICAL], columns=CATEGORICAL, drop_first=True, dtype=float
)

X = pd.concat(
    [df[NUMERICAL].reset_index(drop=True),
     categorical_encoded.reset_index(drop=True)],
    axis=1
)

X_train = X.loc[train_mask].copy()
X_test = X.loc[test_mask].copy()
y_train = df.loc[train_mask, TARGET]
y_test = df.loc[test_mask, TARGET]

# Impute missing numerical values using training-set medians only.
medians = X_train[NUMERICAL].median()
X_train[NUMERICAL] = X_train[NUMERICAL].fillna(medians)
X_test[NUMERICAL] = X_test[NUMERICAL].fillna(medians)

if X_train.isna().any().any() or X_test.isna().any().any():
    raise ValueError("Missing feature values remain after preprocessing.")

print("\nDATA SPLIT")
print("Total records:", len(df))
print("Unique drug pairs:", len(unique_pairs))
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Training drug pairs:", len(pairs_train))
print("Testing drug pairs:", len(pairs_test))
print("Feature count:", X_train.shape[1])

# Confirm no drug pair occurs in both partitions.
assert set(pairs_train).isdisjoint(set(pairs_test))

print("\nTraining Random Forest on REAL data...")
model = RandomForestRegressor(
    n_estimators=300,
    max_depth=None,
    min_samples_split=5,
    min_samples_leaf=4,
    max_features="sqrt",
    random_state=42,
    n_jobs=-1
)
model.fit(X_train, y_train)

predictions = model.predict(X_test)

metrics = {
    "MAE": float(mean_absolute_error(y_test, predictions)),
    "RMSE": float(np.sqrt(mean_squared_error(y_test, predictions))),
    "R2": float(r2_score(y_test, predictions)),
    "Pearson_r": float(pearsonr(y_test, predictions).statistic)
    if y_test.nunique() > 1 and np.std(predictions) > 0 else None
}

results = {
    "evaluation": "drug_pair_held_out",
    "dataset": str(DATA_PATH.name),
    "records": int(len(df)),
    "unique_drug_pairs": int(len(unique_pairs)),
    "training_records": int(len(X_train)),
    "testing_records": int(len(X_test)),
    "feature_count": int(X_train.shape[1]),
    "random_state": 42,
    "model_parameters": model.get_params(),
    "metrics": metrics
}

output_path = REPORT_DIR / "grouped_evaluation_results.json"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4)

print("\nHELD-OUT EVALUATION RESULTS")
for name, value in metrics.items():
    print(f"{name}: {value}")

print("\nReport saved to:", output_path)
print("Existing improved_model.pkl was NOT modified.")
