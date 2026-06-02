from typing import Tuple
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error
from statsmodels.tsa.arima.model import ARIMA


def train_arima_and_forecast(
    series: pd.Series,
    train_ratio: float = 0.8,
    order: Tuple[int, int, int] = (5, 1, 0)
):
    """
    Train ARIMA on a univariate temperature series and evaluate forecast.
    """
    clean = series.dropna()
    split_idx = int(len(clean) * train_ratio)

    train = clean.iloc[:split_idx]
    test = clean.iloc[split_idx:]

    model = ARIMA(train, order=order).fit()
    forecast = model.forecast(steps=len(test))

    mae = mean_absolute_error(test, forecast)
    rmse = mean_squared_error(test, forecast) ** 0.5

    metrics = {"mae": float(mae), "rmse": float(rmse)}
    return model, forecast, metrics
