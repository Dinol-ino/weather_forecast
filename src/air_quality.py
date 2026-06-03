from pathlib import Path
import pandas as pd


BASE = Path(__file__).resolve().parent.parent

DATA = (
    BASE
    / "data"
    / "processed"
    / "cleaned_weather.csv"
)


def get_air():

    if not DATA.exists():
        raise FileNotFoundError(
            f"Processed dataset not found: {DATA}"
        )

    df = pd.read_csv(DATA)

    cols = [
        "air_quality_PM2.5",
        "air_quality_PM10"
    ]

    return df[
        cols
    ].dropna()
