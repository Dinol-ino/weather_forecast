from pathlib import Path
import pandas as pd
import plotly.express as px


BASE_DIR = Path(__file__).resolve().parent.parent

DATA = (
    BASE_DIR
    / "data"
    / "processed"
    / "cleaned_weather.csv"
)

REPORT = (
    BASE_DIR
    / "reports"
)

REPORT.mkdir(
    exist_ok=True
)


df = pd.read_csv(DATA)


def dataset_summary():

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nMissing:")
    print(df.isnull().sum())


def temperature_distribution():

    fig = px.histogram(
        df,
        x="temperature_celsius",
        nbins=50,
        title="Temperature Distribution"
    )

    fig.write_html(
        REPORT
        / "temperature_distribution.html"
    )


def hottest_cities():

    city = (
        df
        .groupby(
            "location_name"
        )[
            "temperature_celsius"
        ]
        .mean()
        .sort_values(
            ascending=False
        )
        .head(20)
        .reset_index()
    )

    fig = px.bar(
        city,
        x="location_name",
        y="temperature_celsius",
        title="Top Hottest Cities"
    )

    fig.write_html(
        REPORT
        / "hottest_cities.html"
    )


def correlation():

    cols = [
        "temperature_celsius",
        "humidity",
        "wind_kph",
        "pressure_mb"
    ]

    corr = df[
        cols
    ].corr()

    fig = px.imshow(
        corr,
        text_auto=True,
        title="Correlation"
    )

    fig.write_html(
        REPORT
        / "correlation.html"
    )


def main():

    dataset_summary()

    temperature_distribution()

    hottest_cities()

    correlation()

    print(
        "\nEDA reports generated."
    )


if __name__ == "__main__":
    main()