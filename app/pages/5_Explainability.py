import streamlit as st
from pathlib import Path


BASE = Path(__file__).resolve().parents[2]
SHAP_IMG = (
    BASE
    / "reports"
    / "shap_summary.png"
)

st.title(
    "Model Explainability"
)

if SHAP_IMG.exists():
    st.image(str(SHAP_IMG))
else:
    st.warning("SHAP summary image not found. Run src/shap_analysis.py first.")
