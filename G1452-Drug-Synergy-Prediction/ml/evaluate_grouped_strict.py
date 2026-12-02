import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import pearsonr
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "processed" / "integrated_dataset.csv"
REPORT_DIR = ROOT / "ml" / "reports"

CATEGORICAL = ["cell_norm", "d1_norm", "d2_norm"]
NUMERICAL = [
    "d1_LN_IC50", "d1_AUC", "d1_Z_SCORE",
    "d2_LN_IC50", "d2_AUC", "d2_Z_SCORE"
]
TARGET = "synergy_zip"

print("Loading real integrated dataset...")
df = pd.read_csv(DATA_PATH, low_memory=False)

required = CATEGORICAL + NUMERICAL + [TARGET]
missing = [c for c in required if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns: {missing}")

df[TARGET] = pd.to_numeric(df[TARGET], errors="coerce")
df[NUMERICAL] = df[NUMERICAL].apply(
    pd.to_numeric, errors="coerce"
).replace([np.inf, -np.inf], np.nan)

df = df.dropna(subset=[TARGET]).copy()

for col in CATEGORICAL:
    df[col] = df[col].fillna("__missing__").astype(str).str.strip()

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

X = df[CATEGORICAL + NUMERICAL]
y = df[TARGET]

X_train, X_test = X.loc[train_mask], X.loc[test_mask]
y_train, y_test = y.loc[train_mask], y.loc[test_mask]

assert set(pairs_train).isdisjoint(set(pairs_test))

preprocessor = ColumnTransformer([
    ("numerical", SimpleImputer(strategy="median"), NUMERICAL),
    ("categorical", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL)
])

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

print("\nTraining with training-only preprocessing...")
model.fit(X_train, y_train)
predictions = model.predict(X_test)

metrics = {
    "MAE": float(mean_absolute_error(y_test, predictions)),
    "RMSE": float(np.sqrt(mean_squared_error(y_test, predictions))),
    "R2": float(r2_score(y_test, predictions)),
    "Pearson_r": (
        float(pearsonr(y_test, predictions).statistic)
        if y_test.nunique() > 1 and np.std(predictions) > 0
        else None
    )
}

results = {
    "evaluation": "strict_drug_pair_held_out",
    "dataset": DATA_PATH.name,
    "records": len(df),
    "unique_drug_pairs": len(unique_pairs),
    "training_records": len(X_train),
    "testing_records": len(X_test),
    "training_pairs": len(pairs_train),
    "testing_pairs": len(pairs_test),
    "feature_count_after_training_fit": int(
        model.named_steps["preprocessor"].transform(X_train).shape[1]
    ),
    "preprocessing": "fitted on training data only",
    "metrics": metrics
}

REPORT_DIR.mkdir(parents=True, exist_ok=True)
output = REPORT_DIR / "strict_grouped_evaluation_results.json"

with open(output, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=4)

print("\nSTRICT HELD-OUT RESULTS")
for name, value in metrics.items():
    print(f"{name}: {value}")

print("\nReport saved to:", output)
print("Existing model files were NOT modified.")
