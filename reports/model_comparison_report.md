# ARIMA vs XGBoost Comparison

## Setup
- Dataset: `data/processed/cleaned_weather.csv`
- Target: `temperature_celsius`
- Test Split: 20% (`random_state=42`)
- XGBoost Features: `humidity`, `wind_kph`, `pressure_mb`, `temp_lag1`, `temp_roll7`
- ARIMA Order: `(5,1,0)`

## Results
| Model | MAE | RMSE |
|---|---:|---:|
| XGBoost | 3.6925 | 5.1057 |
| ARIMA | 9.9242 | 11.3966 |

## Conclusion
- Better model by RMSE: **XGBoost**
- This report is generated from the current local model and processed dataset.
