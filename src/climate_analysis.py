from pathlib import Path
import pandas as pd


BASE = Path(__file__).resolve().parent.parent

DATA = (
    BASE
    / "data"
    / "processed"
    / "cleaned_weather.csv"
)


def monthly_temperature():

    if not DATA.exists():
        raise FileNotFoundError(
            f"Processed dataset not found: {DATA}"
        )

    df = pd.read_csv(DATA)

    climate = (
        df.groupby(
            "month"
        )[
            "temperature_celsius"
        ]
        .mean()
        .reset_index()
    )

    return climate
