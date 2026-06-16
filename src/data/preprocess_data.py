"""Preprocesamiento para convertir datos históricos en secuencias LSTM."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

from src.config import TRAIN_RATIO, VALIDATION_RATIO


def create_sequences(values: np.ndarray, window_size: int) -> tuple[np.ndarray, np.ndarray]:
    """Crea ventanas temporales X/y para predicción del siguiente valor."""
    x_data, y_data = [], []

    for index in range(window_size, len(values)):
        x_data.append(values[index - window_size:index])
        y_data.append(values[index])

    return np.array(x_data), np.array(y_data)


def prepare_lstm_dataset(
    df: pd.DataFrame,
    target_column: str = "Close",
    window_size: int = 60,
) -> dict[str, object]:
    """Normaliza la variable objetivo y construye splits cronológicos."""
    if target_column not in df.columns:
        raise ValueError(f"No existe la columna objetivo: {target_column}")

    values = df[[target_column]].astype(float).values
    sequence_count = len(values) - window_size
    if sequence_count <= 0:
        raise ValueError("No hay suficientes registros para crear secuencias LSTM.")

    train_end = int(sequence_count * TRAIN_RATIO)
    val_end = int(sequence_count * (TRAIN_RATIO + VALIDATION_RATIO))

    if train_end <= 0 or val_end <= train_end or sequence_count <= val_end:
        raise ValueError("No hay suficientes registros para crear splits cronológicos LSTM.")

    # El scaler se ajusta solo con el tramo de entrenamiento para evitar fuga de datos.
    train_value_end = window_size + train_end
    scaler = MinMaxScaler(feature_range=(0, 1))
    scaler.fit(values[:train_value_end])
    scaled_values = scaler.transform(values)

    x_data, y_data = create_sequences(scaled_values, window_size)

    return {
        "X_train": x_data[:train_end],
        "y_train": y_data[:train_end],
        "X_val": x_data[train_end:val_end],
        "y_val": y_data[train_end:val_end],
        "X_test": x_data[val_end:],
        "y_test": y_data[val_end:],
        "scaler": scaler,
    }
