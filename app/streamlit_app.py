import streamlit as st

st.set_page_config(
    page_title="Weather Forecast",
    layout="wide"
)

st.title(
    "Weather Forecast Dashboard"
)

st.markdown(
"""
Use sidebar to navigate:

• EDA  
• Climate  
• Air Quality  
• Forecasting  
• Explainability
"""
)

st.success(
    "Dashboard Ready"
)