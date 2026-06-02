import pandas as pd


def add_weather_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Create forecasting features used by train.py and Streamlit prediction.
    """
    out = df.copy()

    out["temp_lag1"] = out["temperature_celsius"].shift(1)
    out["temp_roll7"] = out["temperature_celsius"].rolling(7).mean()
    out["temp_humidity"] = (
        out["temperature_celsius"] * out["humidity"]
    ) / 100

    return out
