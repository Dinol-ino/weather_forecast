from pathlib import Path
import pandas as pd
import joblib
import shap


BASE_DIR = Path(__file__).resolve().parent.parent

DATA = (
    BASE_DIR
    / "data"
    / "processed"
    / "cleaned_weather.csv"
)

MODEL = (
    BASE_DIR
    / "models"
    / "weather_xgb.pkl"
)

REPORTS = (
    BASE_DIR
    / "reports"
)

REPORTS.mkdir(
    exist_ok=True
)


df = pd.read_csv(DATA)

FEATURES = [
    "humidity",
    "wind_kph",
    "pressure_mb",
    "temp_lag1",
    "temp_roll7"
]


df = df.dropna()

X = df[
    FEATURES
].head(500)


model = joblib.load(
    MODEL
)


print(
    "\nGenerating SHAP..."
)

explainer = shap.Explainer(
    model
)

values = explainer(
    X
)


shap.summary_plot(
    values,
    X,
    show=False
)

import matplotlib.pyplot as plt

plt.savefig(
    REPORTS
    / "shap_summary.png",
    bbox_inches="tight"
)

print(
    "\nSaved SHAP"
)