
import os
import re
import json
import joblib
import pandas as pd
import numpy as np

from pathlib import Path
from contextlib import asynccontextmanager
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


# ==========================================
# 1. CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent


MODEL_PATH = Path(
    os.getenv(
        "MODEL_PATH",
        str(BASE_DIR / "ml" / "models" / "improved_model.pkl")
    )
)

SCHEMA_PATH = Path(
    os.getenv(
        "SCHEMA_PATH",
        str(BASE_DIR / "ml" / "models" / "feature_schema.json")
    )
)

GDSC_PATH = Path(
    os.getenv(
        "GDSC_PATH",
        str(BASE_DIR / "data" / "processed" / "gdsc_clean.csv")
    )
)


# ==========================================
# 2. GLOBAL MODEL OBJECTS
# ==========================================

model = None
feature_columns = []
categorical_columns = []
numerical_columns = []
target_column = None
gdsc_lookup = None


# ==========================================
# 3. NORMALIZATION
# Must match training normalization
# ==========================================

def normalize_id(value: str) -> str:
    if not value:
        raise ValueError("Input cannot be empty")

    normalized = re.sub(
        r"[^a-z0-9]",
        "",
        str(value).strip().lower()
    )

    if normalized in {"", "666", "nan", "none", "null", "na"}:
        raise ValueError("Invalid drug or cell-line identifier")

    return normalized


# ==========================================
# 4. LOAD MODEL AND DATA
# ==========================================

def load_artifacts():

    global model
    global feature_columns
    global categorical_columns
    global numerical_columns
    global target_column
    global gdsc_lookup

    required_files = [
        MODEL_PATH,
        SCHEMA_PATH,
        GDSC_PATH
    ]

    for path in required_files:
        if not path.exists():
            raise FileNotFoundError(
                f"Required artifact not found: {path}"
            )

    # Load trusted model artifact
    model = joblib.load(MODEL_PATH)

    # Load feature schema
    with open(SCHEMA_PATH, "r") as f:
        schema = json.load(f)

    feature_columns = schema["improved_features"]
    categorical_columns = schema["categorical_source_columns"]
    numerical_columns = schema["gdsc2_numerical_features"]
    target_column = schema["target_column"]

    # Check required schema
    expected_categorical = [
        "cell_norm",
        "d1_norm",
        "d2_norm"
    ]

    expected_numerical = [
        "d1_LN_IC50",
        "d1_AUC",
        "d1_Z_SCORE",
        "d2_LN_IC50",
        "d2_AUC",
        "d2_Z_SCORE"
    ]

    if categorical_columns != expected_categorical:
        raise ValueError("Unexpected categorical feature schema")

    if numerical_columns != expected_numerical:
        raise ValueError("Unexpected numerical feature schema")

    if target_column != "synergy_zip":
        raise ValueError("Unexpected prediction target")

    # Check model and schema compatibility
    if hasattr(model, "n_features_in_"):
        if model.n_features_in_ != len(feature_columns):
            raise ValueError(
                "Model feature count does not match feature schema"
            )

    # Load cleaned GDSC2 response lookup
    gdsc = pd.read_csv(GDSC_PATH)

    required_columns = [
        "cell_norm",
        "drug_norm",
        "LN_IC50",
        "AUC",
        "Z_SCORE"
    ]

    missing = set(required_columns) - set(gdsc.columns)

    if missing:
        raise ValueError(
            f"GDSC lookup is missing columns: {sorted(missing)}"
        )

    gdsc = gdsc[required_columns].copy()

    gdsc = gdsc.dropna(
        subset=[
            "cell_norm",
            "drug_norm",
            "LN_IC50",
            "AUC",
            "Z_SCORE"
        ]
    )

    # Ensure the lookup has one record per actual join key
    if gdsc.duplicated(
        subset=["cell_norm", "drug_norm"]
    ).any():
        raise ValueError(
            "Duplicate GDSC lookup keys found. "
            "Resolve them before starting the API."
        )

    gdsc_lookup = gdsc.set_index(
        ["cell_norm", "drug_norm"]
    ).sort_index()

    print("G1452 model loaded successfully")
    print("Number of features:", len(feature_columns))
    print("GDSC lookup records:", len(gdsc_lookup))


# ==========================================
# 5. APPLICATION LIFESPAN
# ==========================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    load_artifacts()
    yield


app = FastAPI(
    title="G1452 Drug Synergy Prediction API",
    description=(
        "Predicts ZIP drug synergy scores using "
        "DrugComb and GDSC2 monotherapy response features."
    ),
    version="1.0.0",
    lifespan=lifespan
)


# ==========================================
# 6. CORS
# ==========================================

allowed_origins = os.getenv(
    "FRONTEND_ORIGINS",
    "http://localhost:5173,http://127.0.0.1:5173"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in allowed_origins],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"]
)


# ==========================================
# 7. REQUEST VALIDATION
# ==========================================

class PredictionRequest(BaseModel):

    drug_a: str = Field(min_length=1, max_length=150)
    drug_b: str = Field(min_length=1, max_length=150)
    cell_line: str = Field(min_length=1, max_length=100)


# ==========================================
# 8. HEALTH ENDPOINT
# ==========================================

@app.get("/")
def root():
    return {
        "project": "G1452",
        "message": "Drug Synergy Prediction API",
        "docs": "/docs"
    }


@app.get("/api/v1/health")
def health():

    return {
        "status": "healthy" if model is not None else "not_ready",
        "model_loaded": model is not None,
        "lookup_loaded": gdsc_lookup is not None
    }


# ==========================================
# 9. MODEL INFORMATION ENDPOINT
# ==========================================

@app.get("/api/v1/model-info")
def model_info():

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not loaded"
        )

    return {
        "project": "G1452",
        "model": type(model).__name__,
        "target": target_column,
        "feature_count": len(feature_columns),
        "categorical_features": categorical_columns,
        "numerical_features": numerical_columns
    }


# ==========================================
# 10. AVAILABLE DRUGS
# ==========================================

@app.get("/api/v1/drugs")
def get_drugs():

    if gdsc_lookup is None:
        raise HTTPException(
            status_code=503,
            detail="GDSC lookup is unavailable"
        )

    drugs = sorted(
        gdsc_lookup.index.get_level_values(
            "drug_norm"
        ).unique().tolist()
    )

    return {
        "count": len(drugs),
        "drugs": drugs
    }


# ==========================================
# 11. AVAILABLE CELL LINES
# ==========================================

@app.get("/api/v1/cell-lines")
def get_cell_lines():

    if gdsc_lookup is None:
        raise HTTPException(
            status_code=503,
            detail="GDSC lookup is unavailable"
        )

    cell_lines = sorted(
        gdsc_lookup.index.get_level_values(
            "cell_norm"
        ).unique().tolist()
    )

    return {
        "count": len(cell_lines),
        "cell_lines": cell_lines
    }


# ==========================================
# 12. FEATURE ENGINEERING FOR PREDICTION
# ==========================================

def build_feature_vector(
    drug_a: str,
    drug_b: str,
    cell_line: str
):

    d1 = normalize_id(drug_a)
    d2 = normalize_id(drug_b)
    cell = normalize_id(cell_line)

    if d1 == d2:
        raise HTTPException(
            status_code=400,
            detail="Please select two different drugs"
        )

    # Retrieve both single-agent response profiles
    try:
        response_a = gdsc_lookup.loc[(cell, d1)]
        response_b = gdsc_lookup.loc[(cell, d2)]

    except KeyError:
        raise HTTPException(
            status_code=404,
            detail=(
                "Matching GDSC2 response values were not found "
                "for both drugs in this cell line."
            )
        )

    # Start with exact training feature order
    row = {
        feature: 0.0
        for feature in feature_columns
    }

    # Reconstruct pandas get_dummies columns.
    # Training used drop_first=True.
    categorical_values = {
        "cell_norm": cell,
        "d1_norm": d1,
        "d2_norm": d2
    }

    for column, value in categorical_values.items():

        dummy_column = f"{column}_{value}"

        # If this was the dropped reference category,
        # all dummy values for that source are zero.
        if dummy_column in row:
            row[dummy_column] = 1.0

    # Insert the six GDSC2 numerical features
    response_values = {
        "d1_LN_IC50": float(response_a["LN_IC50"]),
        "d1_AUC": float(response_a["AUC"]),
        "d1_Z_SCORE": float(response_a["Z_SCORE"]),

        "d2_LN_IC50": float(response_b["LN_IC50"]),
        "d2_AUC": float(response_b["AUC"]),
        "d2_Z_SCORE": float(response_b["Z_SCORE"])
    }

    for feature, value in response_values.items():

        if feature not in row:
            raise ValueError(
                f"Feature missing from model schema: {feature}"
            )

        row[feature] = value

    # Exact column order used during model training
    X = pd.DataFrame(
        [[row[column] for column in feature_columns]],
        columns=feature_columns
    )

    if not np.isfinite(X.to_numpy(dtype=float)).all():
        raise ValueError("Invalid numerical feature values")

    return X, d1, d2, cell


# ==========================================
# 13. PREDICTION ENDPOINT
# ==========================================

@app.post("/api/v1/predict")
def predict(request: PredictionRequest):

    if model is None or gdsc_lookup is None:
        raise HTTPException(
            status_code=503,
            detail="Prediction service is not ready"
        )

    try:

        X, d1, d2, cell = build_feature_vector(
            request.drug_a,
            request.drug_b,
            request.cell_line
        )

        prediction = float(model.predict(X)[0])

        if not np.isfinite(prediction):
            raise ValueError("Model returned an invalid prediction")

        return {
            "project": "G1452",
            "drug_a": d1,
            "drug_b": d2,
            "cell_line": cell,
            "predicted_synergy_zip": round(prediction, 4),
            "target": "synergy_zip",
            "model": type(model).__name__,
            "message": (
                "Prediction generated successfully. "
                "This is a computational estimate, not clinical advice."
            )
        }

    except HTTPException:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(exc)}"
        )
