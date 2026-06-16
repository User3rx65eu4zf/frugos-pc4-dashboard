"""Generación de predicciones con el modelo LSTM entrenado."""

import json
from pathlib import Path

import joblib
import pandas as pd
from tensorflow.keras.models import load_model

from src.config import CLEAN_DATA_PATH, MODEL_METADATA_PATH, MODEL_PATH, PREDICTIONS_PATH, SCALER_PATH, SOURCE_NAME, SYMBOL, TARGET_COLUMN, WINDOW_SIZE


def generate_prediction(window_size: int = WINDOW_SIZE) -> Path:
    """Genera la predicción del siguiente periodo usando los últimos valores disponibles."""
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"No existe el modelo entrenado: {MODEL_PATH}")
    if not SCALER_PATH.exists():
        raise FileNotFoundError(f"No existe el scaler entrenado: {SCALER_PATH}")

    PREDICTIONS_PATH.parent.mkdir(parents=True, exist_ok=True)

    metadata = {}
    if MODEL_METADATA_PATH.exists():
        metadata = json.loads(MODEL_METADATA_PATH.read_text(encoding="utf-8"))
        window_size = int(metadata.get("window_size", window_size))

    df = pd.read_csv(CLEAN_DATA_PATH, parse_dates=["Date"])
    df = df.sort_values("Date").reset_index(drop=True)
    start_date = metadata.get("start_date")
    if start_date:
        df = df[df["Date"] >= pd.Timestamp(start_date)].reset_index(drop=True)
    if len(df) < window_size:
        raise ValueError(f"No hay suficientes registros para ventana {window_size} en el periodo productivo.")

    model = load_model(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)

    target_column = metadata.get("target_column", TARGET_COLUMN)
    close_values = df[[target_column]].astype(float).values
    scaled_values = scaler.transform(close_values)
    last_window = scaled_values[-window_size:].reshape(1, window_size, 1)

    scaled_prediction = model.predict(last_window, verbose=0)
    predicted_value = scaler.inverse_transform(scaled_prediction)[0][0]
    last_value = close_values[-1][0]
    variation = ((predicted_value - last_value) / last_value) * 100

    trend = "alcista" if variation > 0.5 else "bajista" if variation < -0.5 else "estable"

    result = pd.DataFrame(
        [
            {
                "symbol": "^IXIC",
                "source": SOURCE_NAME,
                "period_name": metadata.get("period_name"),
                "window_size": window_size,
                "last_date": df["Date"].iloc[-1].date() if "Date" in df.columns else None,
                "last_close": last_value,
                "predicted_close": predicted_value,
                "variation_percent": variation,
                "trend": trend,
            }
        ]
    )
    result.to_csv(PREDICTIONS_PATH, index=False)
    return PREDICTIONS_PATH


if __name__ == "__main__":
    generate_prediction()
