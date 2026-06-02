from typing import Dict, List, Tuple
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error
from xgboost import XGBRegressor


def train_xgboost(
    df: pd.DataFrame,
    feature_cols: List[str],
    target_col: str,
    test_size: float = 0.2,
    random_state: int = 42
) -> Tuple[XGBRegressor, Dict[str, float]]:
    """
    Train an XGBoost regressor and return model + evaluation metrics.
    """
    clean = df.dropna(subset=feature_cols + [target_col])
    X = clean[feature_cols]
    y = clean[target_col]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state
    )

    model = XGBRegressor(
        n_estimators=300,
        max_depth=8,
        learning_rate=0.05
    )
    model.fit(X_train, y_train)

    pred = model.predict(X_test)
    mae = mean_absolute_error(y_test, pred)
    rmse = mean_squared_error(y_test, pred) ** 0.5

    return model, {"mae": float(mae), "rmse": float(rmse)}
