"""Entrenamiento del modelo LSTM para ^IXIC."""

from datetime import datetime
import json
from pathlib import Path

import joblib
import pandas as pd

from src.config import (
    BATCH_SIZE,
    CLEAN_DATA_PATH,
    EPOCHS,
    METRICS_PATH,
    MODEL_METADATA_PATH,
    MODEL_PATH,
    SCALER_PATH,
    SOURCE_NAME,
    SYMBOL,
    TARGET_COLUMN,
    WINDOW_SIZE,
)
from src.evaluation.experiments import append_experiment_result
from src.data.preprocess_data import prepare_lstm_dataset
from src.evaluation.metrics import calculate_regression_metrics
from src.models.lstm_model import build_lstm_model


def train_lstm_model(
    window_size: int = WINDOW_SIZE,
    epochs: int = EPOCHS,
    batch_size: int = BATCH_SIZE,
    *,
    period_name: str = "full",
    start_date: str | None = None,
    selected_experiment: dict[str, object] | None = None,
) -> Path:
    """Entrena el modelo LSTM y guarda modelo, scaler y métricas iniciales."""
    if not CLEAN_DATA_PATH.exists():
        raise FileNotFoundError(f"No existe el dataset limpio: {CLEAN_DATA_PATH}")

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    METRICS_PATH.parent.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(CLEAN_DATA_PATH, parse_dates=["Date"])
    df = df.sort_values("Date").reset_index(drop=True)
    if start_date:
        df = df[df["Date"] >= pd.Timestamp(start_date)].reset_index(drop=True)
    if df.empty:
        raise ValueError(f"No hay datos para el periodo {period_name} desde {start_date}.")

    dataset = prepare_lstm_dataset(df, target_column=TARGET_COLUMN, window_size=window_size)

    model = build_lstm_model((dataset["X_train"].shape[1], dataset["X_train"].shape[2]))
    model.fit(
        dataset["X_train"],
        dataset["y_train"],
        validation_data=(dataset["X_val"], dataset["y_val"]),
        epochs=epochs,
        batch_size=batch_size,
        verbose=1,
    )

    predictions = model.predict(dataset["X_test"])
    scaler = dataset["scaler"]
    y_test = scaler.inverse_transform(dataset["y_test"])
    y_pred = scaler.inverse_transform(predictions)
    metrics = calculate_regression_metrics(y_test, y_pred)
    period = f"{df['Date'].iloc[0].date()} a {df['Date'].iloc[-1].date()}"

    model.save(MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)

    metadata = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "symbol": SYMBOL,
        "source": SOURCE_NAME,
        "target_column": TARGET_COLUMN,
        "period_name": period_name,
        "start_date": start_date,
        "period": period,
        "window_size": window_size,
        "epochs": epochs,
        "batch_size": batch_size,
        "train_samples": len(dataset["X_train"]),
        "val_samples": len(dataset["X_val"]),
        "test_samples": len(dataset["X_test"]),
        "metrics": metrics,
        "model_path": str(MODEL_PATH),
        "scaler_path": str(SCALER_PATH),
        "preprocessing": "MinMaxScaler fit only on chronological training values",
        "selected_experiment": selected_experiment,
    }
    MODEL_METADATA_PATH.write_text(json.dumps(metadata, indent=2), encoding="utf-8")

    METRICS_PATH.write_text(
        "# Resultados de validación\n\n"
        "## Modelo productivo actual\n\n"
        f"- Símbolo: {SYMBOL}\n"
        f"- Fuente: {SOURCE_NAME}\n"
        f"- Periodo seleccionado: {period_name}\n"
        f"- Periodo: {period}\n"
        f"- Ventana temporal: {window_size}\n"
        f"- Épocas: {epochs}\n"
        f"- Batch size: {batch_size}\n"
        f"- Train/Val/Test: {len(dataset['X_train'])}/{len(dataset['X_val'])}/{len(dataset['X_test'])}\n"
        f"- MAE: {metrics['mae']:.4f}\n"
        f"- MSE: {metrics['mse']:.4f}\n"
        f"- RMSE: {metrics['rmse']:.4f}\n"
        f"- MAPE: {metrics['mape']:.4f}%\n",
        encoding="utf-8",
    )

    append_experiment_result(
        period=period,
        window_size=window_size,
        epochs=epochs,
        batch_size=batch_size,
        metrics=metrics,
        notes=f"Modelo productivo LSTM; periodo={period_name}; metadata={MODEL_METADATA_PATH}",
    )

    return MODEL_PATH


if __name__ == "__main__":
    train_lstm_model()
