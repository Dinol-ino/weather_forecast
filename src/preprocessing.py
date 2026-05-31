import pandas as pd
import numpy as np
from pathlib import Path


import pandas as pd
import numpy as np
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

RAW_PATH = (
    BASE_DIR
    / "data"
    / "raw"
    / "GlobalWeatherRepository.csv"
)

OUTPUT_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "cleaned_weather.csv"
)

def load_data():

    df = pd.read_csv(RAW_PATH)

    print("\nShape:", df.shape)

    return df


def clean_dates(df):

    df["last_updated"] = pd.to_datetime(
        df["last_updated"],
        errors="coerce"
    )

    df = df.sort_values("last_updated")

    df["year"] = df["last_updated"].dt.year
    df["month"] = df["last_updated"].dt.month
    df["day"] = df["last_updated"].dt.day
    df["day_of_week"] = df["last_updated"].dt.dayofweek

    return df


def fill_missing(df):

    sequential = [
        "temperature_celsius",
        "feels_like_celsius"
    ]

    for col in sequential:
        if col in df:
            df[col] = df[col].ffill()

    median_cols = [
        "humidity",
        "wind_kph",
        "pressure_mb"
    ]

    for col in median_cols:
        if col in df:
            df[col] = df[col].fillna(
                df[col].median()
            )

    return df


def cap_outliers(df, cols):

    for col in cols:

        if col not in df:
            continue

        q1 = df[col].quantile(.25)
        q3 = df[col].quantile(.75)

        iqr = q3 - q1

        low = q1 - 1.5 * iqr
        high = q3 + 1.5 * iqr

        df[col] = df[col].clip(low, high)

    return df


def feature_engineering(df):

    df["temp_lag1"] = (
        df["temperature_celsius"]
        .shift(1)
    )

    df["temp_roll7"] = (
        df["temperature_celsius"]
        .rolling(7)
        .mean()
    )

    df["temp_humidity"] = (
        df["temperature_celsius"]
        * df["humidity"]
    ) / 100

    return df


def save(df):

    Path(
        "data/processed"
    ).mkdir(
        exist_ok=True
    )

    df.to_csv(
        OUTPUT_PATH,
        index=False
    )

    print(
        "\nSaved:",
        OUTPUT_PATH
    )


def main():

    df = load_data()

    df = clean_dates(df)

    df = fill_missing(df)

    df = cap_outliers(
        df,
        [
            "temperature_celsius",
            "humidity",
            "wind_kph"
        ]
    )

    df = feature_engineering(df)

    save(df)


if __name__ == "__main__":
    main()