import streamlit as st
import pandas as pd
import joblib
from pathlib import Path


BASE = Path(__file__).resolve().parents[2]

MODEL = (
    BASE
    / "models"
    / "weather_xgb.pkl"
)

model = joblib.load(
    MODEL
)

st.title(
    "Temperature Prediction"
)

humidity = st.slider(
    "Humidity",
    0,
    100,
    50
)

wind = st.slider(
    "Wind",
    0,
    100,
    20
)

pressure = st.slider(
    "Pressure",
    800,
    1100,
    1000
)

lag = st.slider(
    "Previous Temp",
    -20,
    50,
    25
)

roll = st.slider(
    "Rolling Temp",
    -20,
    50,
    25
)

if st.button(
    "Predict"
):

    feature_cols = [
        "humidity",
        "wind_kph",
        "pressure_mb",
        "temp_lag1",
        "temp_roll7"
    ]

    x = pd.DataFrame([[
        humidity,
        wind,
        pressure,
        lag,
        roll
    ]], columns=feature_cols)

    pred = model.predict(
        x
    )[0]

    st.success(
        f"{pred:.2f} °C"
    )
