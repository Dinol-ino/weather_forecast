from pathlib import Path
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error
)

from xgboost import XGBRegressor


# ======================
# Paths
# ======================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA = (
    BASE_DIR
    / "data"
    / "processed"
    / "cleaned_weather.csv"
)

MODELS = (
    BASE_DIR
    / "models"
)

REPORTS = (
    BASE_DIR
    / "reports"
)

MODELS.mkdir(
    exist_ok=True
)

REPORTS.mkdir(
    exist_ok=True
)


# ======================
# Load Data
# ======================

df = pd.read_csv(DATA)

FEATURES = [
    "humidity",
    "wind_kph",
    "pressure_mb",
    "temp_lag1",
    "temp_roll7"
]

TARGET = "temperature_celsius"

df = df.dropna()

X = df[FEATURES]

y = df[TARGET]


# ======================
# Split
# ======================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)


# ======================
# Train
# ======================

model = XGBRegressor(
    n_estimators=300,
    max_depth=8,
    learning_rate=0.05
)

print("\nTraining...")

model.fit(
    X_train,
    y_train
)


# ======================
# Predict
# ======================

pred = model.predict(
    X_test
)


# ======================
# Metrics
# ======================

mae = mean_absolute_error(
    y_test,
    pred
)

rmse = (
    mean_squared_error(
        y_test,
        pred
    ) ** 0.5
)

print(
    f"\nMAE: {mae:.2f}"
)

print(
    f"RMSE: {rmse:.2f}"
)


# ======================
# Save Model
# ======================

joblib.dump(
    model,
    MODELS
    / "weather_xgb.pkl"
)

print(
    "\nModel Saved"
)


# ======================
# Save Predictions
# ======================

predictions = pd.DataFrame({
    "actual": y_test.values,
    "predicted": pred
})

predictions.to_csv(
    REPORTS
    / "predictions.csv",
    index=False
)

print(
    "Predictions Saved"
)


# ======================
# Save Metrics
# ======================

metrics = f"""
MAE = {mae:.4f}
RMSE = {rmse:.4f}
"""

with open(
    REPORTS
    / "metrics.txt",
    "w"
) as f:

    f.write(metrics)

print(
    "Metrics Saved"
)