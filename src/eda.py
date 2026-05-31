import pandas as pd
import plotly.express as px


df = pd.read_csv(
"data/processed/cleaned_weather.csv"
)


def temp_distribution():

    fig = px.histogram(
        df,
        x="temperature_celsius",
        nbins=50,
        title="Temperature Distribution"
    )

    fig.show()


def hottest_cities():

    city = (
        df
        .groupby("location_name")
        ["temperature_celsius"]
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
        y="temperature_celsius"
    )

    fig.show()


if __name__ == "__main__":

    temp_distribution()

    hottest_cities()