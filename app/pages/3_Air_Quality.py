import streamlit as st
import plotly.express as px
import sys
from pathlib import Path


BASE = Path(__file__).resolve().parents[2]

sys.path.append(
    str(BASE)
)

from src.air_quality import get_air


st.title(
    "Air Quality"
)

try:
    df = get_air()

    fig = px.box(
        df
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
except FileNotFoundError:
    st.warning(
        "The processed dataset is not available in this deployment, so the air quality chart cannot be shown."
    )
