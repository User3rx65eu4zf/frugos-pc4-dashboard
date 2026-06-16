"""Promueve a producción la mejor configuración experimental registrada."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.models.train import train_lstm_model


RESULTS_PATH = Path("models") / "experiments" / "experiment_results.csv"


def promote_best_experiment() -> Path:
    """Selecciona por RMSE y MAPE, y reentrena producción con scaler propio."""
    if not RESULTS_PATH.exists():
        raise FileNotFoundError(f"No existe el registro de experimentos: {RESULTS_PATH}")

    results = pd.read_csv(RESULTS_PATH)
    required_columns = {"rmse", "mape", "period_name", "start_date", "window_size", "epochs", "batch_size", "model_path"}
    missing_columns = sorted(required_columns - set(results.columns))
    if missing_columns:
        raise ValueError(f"Faltan columnas en {RESULTS_PATH}: {', '.join(missing_columns)}")

    best = results.sort_values(["rmse", "mape"], ascending=[True, True]).iloc[0].to_dict()
    model_path = Path(str(best["model_path"]))
    if not model_path.exists():
        raise FileNotFoundError(f"El modelo experimental ganador no existe: {model_path}")

    scaler_path = model_path.with_suffix(".joblib")
    selected_experiment = {
        "selection_rule": "min rmse, then min mape",
        "source_results": str(RESULTS_PATH),
        "source_model_path": str(model_path),
        "source_scaler_path": str(scaler_path) if scaler_path.exists() else None,
        "promotion_mode": "retrained production model because experiment scaler artifact was not available",
        "period_name": best["period_name"],
        "start_date": best["start_date"],
        "window_size": int(best["window_size"]),
        "epochs": int(best["epochs"]),
        "batch_size": int(best["batch_size"]),
        "rmse": float(best["rmse"]),
        "mape": float(best["mape"]),
    }

    return train_lstm_model(
        window_size=int(best["window_size"]),
        epochs=int(best["epochs"]),
        batch_size=int(best["batch_size"]),
        period_name=str(best["period_name"]),
        start_date=str(best["start_date"]),
        selected_experiment=selected_experiment,
    )


if __name__ == "__main__":
    promoted_path = promote_best_experiment()
    print(f"Modelo productivo actualizado: {promoted_path}")
