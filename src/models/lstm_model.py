"""Definición de la arquitectura LSTM base."""

from tensorflow.keras.layers import LSTM, Dense, Dropout, Input
from tensorflow.keras.models import Sequential


def build_lstm_model(input_shape: tuple[int, int]) -> Sequential:
    """Construye y compila el modelo LSTM base."""
    model = Sequential(
        [
            Input(shape=input_shape),
            LSTM(50, return_sequences=True),
            Dropout(0.2),
            LSTM(50, return_sequences=False),
            Dropout(0.2),
            Dense(25),
            Dense(1),
        ]
    )

    model.compile(optimizer="adam", loss="mean_squared_error")
    return model
