import streamlit as st
import plotly.express as px
import sys
from pathlib import Path


BASE = Path(__file__).resolve().parents[2]

sys.path.append(
    str(BASE)
)

from src.climate_analysis import monthly_temperature


st.title(
    "Climate Analysis"
)

try:
    df = monthly_temperature()

    fig = px.line(
        df,
        x="month",
        y="temperature_celsius",
        markers=True
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
except FileNotFoundError:
    st.warning(
        "The processed dataset is not available in this deployment, so the climate chart cannot be shown."
    )
