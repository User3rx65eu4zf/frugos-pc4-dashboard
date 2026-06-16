"""Registro persistente de experimentos del modelo LSTM."""

from __future__ import annotations

from datetime import datetime

import pandas as pd

from src.config import EXPERIMENTS_LOG_PATH, SOURCE_NAME, SYMBOL


def append_experiment_result(
    *,
    period: str,
    window_size: int,
    epochs: int,
    batch_size: int,
    metrics: dict[str, float],
    notes: str = "",
) -> None:
    """Agrega una corrida al log CSV de experimentos."""
    EXPERIMENTS_LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    row = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "symbol": SYMBOL,
        "source": SOURCE_NAME,
        "period": period,
        "window_size": window_size,
        "epochs": epochs,
        "batch_size": batch_size,
        "mae": metrics["mae"],
        "mse": metrics["mse"],
        "rmse": metrics["rmse"],
        "mape": metrics["mape"],
        "notes": notes,
    }

    if EXPERIMENTS_LOG_PATH.exists():
        df = pd.read_csv(EXPERIMENTS_LOG_PATH)
        df = pd.concat([df, pd.DataFrame([row])], ignore_index=True)
    else:
        df = pd.DataFrame([row])

    df.to_csv(EXPERIMENTS_LOG_PATH, index=False)
