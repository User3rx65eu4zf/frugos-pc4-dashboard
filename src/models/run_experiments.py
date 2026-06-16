"""Runner de experimentos LSTM para comparar periodos y ventanas."""

from __future__ import annotations

import argparse
import csv
from datetime import datetime
from pathlib import Path

import pandas as pd

from src.config import BATCH_SIZE, CLEAN_DATA_PATH, SOURCE_NAME, SYMBOL, TARGET_COLUMN
from src.data.preprocess_data import prepare_lstm_dataset
from src.evaluation.experiments import append_experiment_result
from src.evaluation.metrics import calculate_regression_metrics
from src.models.lstm_model import build_lstm_model


PERIODS = {
    "full": "1971-02-05",
    "modern": "2000-01-01",
    "post_crisis": "2009-01-01",
}
DEFAULT_WINDOWS = [30, 60, 90]
DEFAULT_EPOCHS = 20
EXPERIMENTS_DIR = Path("models") / "experiments"
RESULTS_PATH = EXPERIMENTS_DIR / "experiment_results.csv"


def parse_csv_ints(value: str) -> list[int]:
    """Convierte una lista separada por comas en enteros positivos."""
    numbers = [int(item.strip()) for item in value.split(",") if item.strip()]
    if not numbers or any(number <= 0 for number in numbers):
        raise argparse.ArgumentTypeError("Debe informar enteros positivos separados por coma.")
    return numbers


def parse_csv_periods(value: str) -> list[str]:
    """Convierte aliases de periodos separados por comas."""
    periods = [item.strip() for item in value.split(",") if item.strip()]
    unknown = sorted(set(periods) - set(PERIODS))
    if unknown:
        raise argparse.ArgumentTypeError(f"Periodos inválidos: {', '.join(unknown)}")
    return periods


def load_clean_data() -> pd.DataFrame:
    """Carga el dataset limpio y ordena cronológicamente."""
    if not CLEAN_DATA_PATH.exists():
        raise FileNotFoundError(f"No existe el dataset limpio: {CLEAN_DATA_PATH}")

    df = pd.read_csv(CLEAN_DATA_PATH, parse_dates=["Date"])
    df = df.sort_values("Date").reset_index(drop=True)
    return df


def save_result_row(row: dict[str, object]) -> None:
    """Guarda el resultado detallado de una corrida bajo models/experiments."""
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    file_exists = RESULTS_PATH.exists()
    with RESULTS_PATH.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(row.keys()))
        if not file_exists:
            writer.writeheader()
        writer.writerow(row)


def run_experiment(
    df: pd.DataFrame,
    *,
    period_name: str,
    start_date: str,
    window_size: int,
    epochs: int,
    batch_size: int,
) -> dict[str, object]:
    """Entrena y evalúa una configuración LSTM sin tocar el modelo productivo."""
    period_df = df[df["Date"] >= pd.Timestamp(start_date)].reset_index(drop=True)
    if period_df.empty:
        raise ValueError(f"El periodo {period_name} no contiene registros desde {start_date}.")

    dataset = prepare_lstm_dataset(period_df, target_column=TARGET_COLUMN, window_size=window_size)
    model = build_lstm_model((dataset["X_train"].shape[1], dataset["X_train"].shape[2]))
    model.fit(
        dataset["X_train"],
        dataset["y_train"],
        validation_data=(dataset["X_val"], dataset["y_val"]),
        epochs=epochs,
        batch_size=batch_size,
        verbose=0,
    )

    predictions = model.predict(dataset["X_test"], verbose=0)
    scaler = dataset["scaler"]
    y_test = scaler.inverse_transform(dataset["y_test"])
    y_pred = scaler.inverse_transform(predictions)
    metrics = calculate_regression_metrics(y_test, y_pred)

    safe_timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    model_path = EXPERIMENTS_DIR / f"lstm_{period_name}_w{window_size}_e{epochs}_{safe_timestamp}.keras"
    model_path.parent.mkdir(parents=True, exist_ok=True)
    model.save(model_path)

    period = f"{period_df['Date'].iloc[0].date()} a {period_df['Date'].iloc[-1].date()}"
    result = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "symbol": SYMBOL,
        "source": SOURCE_NAME,
        "period_name": period_name,
        "period": period,
        "start_date": start_date,
        "window_size": window_size,
        "epochs": epochs,
        "batch_size": batch_size,
        "train_samples": len(dataset["X_train"]),
        "val_samples": len(dataset["X_val"]),
        "test_samples": len(dataset["X_test"]),
        "mae": metrics["mae"],
        "mse": metrics["mse"],
        "rmse": metrics["rmse"],
        "mape": metrics["mape"],
        "model_path": str(model_path),
    }

    append_experiment_result(
        period=period,
        window_size=window_size,
        epochs=epochs,
        batch_size=batch_size,
        metrics=metrics,
        notes=f"Experimento {period_name}; modelo={model_path}",
    )
    save_result_row(result)
    return result


def run_experiments(periods: list[str], windows: list[int], epochs: int, batch_size: int) -> list[dict[str, object]]:
    """Ejecuta la grilla solicitada y devuelve resultados ordenados por calidad."""
    df = load_clean_data()
    results = []

    for period_name in periods:
        for window_size in windows:
            print(f"Entrenando periodo={period_name} ventana={window_size} epochs={epochs}", flush=True)
            result = run_experiment(
                df,
                period_name=period_name,
                start_date=PERIODS[period_name],
                window_size=window_size,
                epochs=epochs,
                batch_size=batch_size,
            )
            results.append(result)
            print(
                f"RMSE={result['rmse']:.4f} MAPE={result['mape']:.4f}% modelo={result['model_path']}",
                flush=True,
            )

    return sorted(results, key=lambda row: (row["rmse"], row["mape"]))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Ejecuta experimentos LSTM para ^IXIC.")
    parser.add_argument("--periods", type=parse_csv_periods, default=list(PERIODS), help="Aliases separados por coma.")
    parser.add_argument("--windows", type=parse_csv_ints, default=DEFAULT_WINDOWS, help="Ventanas separadas por coma.")
    parser.add_argument("--epochs", type=int, default=DEFAULT_EPOCHS)
    parser.add_argument("--batch-size", type=int, default=BATCH_SIZE)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    results = run_experiments(args.periods, args.windows, args.epochs, args.batch_size)
    best = results[0]
    print("\nMejor configuración por RMSE y luego MAPE:")
    print(
        f"periodo={best['period_name']} ventana={best['window_size']} "
        f"RMSE={best['rmse']:.4f} MAPE={best['mape']:.4f}% modelo={best['model_path']}"
    )


if __name__ == "__main__":
    main()
