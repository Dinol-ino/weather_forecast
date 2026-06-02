# Weather Trend Forecasting - Internship Assessment

This project builds a complete weather analytics and forecasting workflow using:
- Python
- Streamlit
- Pandas
- Plotly
- XGBoost
- SHAP

## Project Structure

```
project/
├── app/
│   ├── streamlit_app.py
│   └── pages/
│       ├── 1_EDA.py
│       ├── 2_Climate.py
│       ├── 3_Air_Quality.py
│       ├── 4_Forecasting.py
│       └── 5_Explainability.py
├── data/
│   ├── raw/
│   └── processed/
├── models/
├── reports/
├── src/
├── requirements.txt
└── README.md
```

## What Is Implemented

- Data cleaning and preprocessing (`src/preprocessing.py`)
- Feature engineering (`temp_lag1`, `temp_roll7`, `temp_humidity`)
- EDA report generation (`src/eda.py`)
- Climate analysis (`src/climate_analysis.py`)
- Air quality analysis (`src/air_quality.py`)
- XGBoost training and evaluation (`src/train.py`)
- ARIMA baseline utility (`src/arima_model.py`)
- SHAP explainability report (`src/shap_analysis.py`)
- Streamlit multi-page dashboard (`app/`)

## Current Model Performance

From XGBoost training:
- MAE: `3.69`
- RMSE: `5.11`

Saved model:
- `models/weather_xgb.pkl`

## Setup

From the `project/` directory:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run Pipeline

1. Preprocess data
```powershell
python src/preprocessing.py
```

2. Generate EDA reports
```powershell
python src/eda.py
```

3. Train XGBoost model
```powershell
python src/train.py
```

4. Generate SHAP summary
```powershell
python src/shap_analysis.py
```

5. Launch Streamlit app
```powershell
streamlit run app/streamlit_app.py
```

## Reports Generated

Inside `reports/`:
- `temperature_distribution.html`
- `correlation.html`
- `hottest_cities.html`
- `metrics.txt`
- `predictions.csv`
- `shap_summary.png`
- `model_comparison_report.md` (ARIMA vs XGBoost)
- `precipitation_trend.html` (monthly precipitation trend)

## Notes

- Forecast page expects model features:
  - `humidity`, `wind_kph`, `pressure_mb`, `temp_lag1`, `temp_roll7`
- If SHAP image is missing in Streamlit, run:
```powershell
python src/shap_analysis.py
```
