import streamlit as st
from pathlib import Path


BASE = Path(__file__).resolve().parents[2]

st.title(
    "EDA Reports"
)

files = [
    "temperature_distribution.html",
    "correlation.html",
    "hottest_cities.html"
]

for file in files:

    p = (
        BASE
        / "reports"
        / file
    )

    if p.exists():

        with open(
            p,
            "r",
            encoding="utf-8"
        ) as f:

            st.components.v1.html(
                f.read(),
                height=700
            )