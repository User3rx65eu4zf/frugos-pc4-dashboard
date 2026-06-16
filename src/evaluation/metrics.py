"""Métricas de evaluación para modelos de regresión financiera."""

import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error


def calculate_regression_metrics(y_true, y_pred) -> dict[str, float]:
    """Calcula MAE, MSE, RMSE y MAPE."""
    mae = mean_absolute_error(y_true, y_pred)
    mse = mean_squared_error(y_true, y_pred)
    rmse = float(np.sqrt(mse))
    mape = float(np.mean(np.abs((y_true - y_pred) / y_true)) * 100)

    return {
        "mae": float(mae),
        "mse": float(mse),
        "rmse": rmse,
        "mape": mape,
    }
