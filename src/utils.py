from pathlib import Path
import pandas as pd


def project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def load_clean_data() -> pd.DataFrame:
    data_path = (
        project_root()
        / "data"
        / "processed"
        / "cleaned_weather.csv"
    )
    return pd.read_csv(data_path)
