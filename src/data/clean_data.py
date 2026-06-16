"""Limpieza básica del dataset histórico del NASDAQ Composite."""

import pandas as pd

from src.config import CLEAN_DATA_PATH, RAW_DATA_PATH


REQUIRED_COLUMNS = ["Date", "Open", "High", "Low", "Close", "Volume"]


def clean_nasdaq_data():
    """Limpia, ordena y guarda los datos históricos de ^IXIC."""
    if not RAW_DATA_PATH.exists():
        raise FileNotFoundError(f"No existe el archivo crudo: {RAW_DATA_PATH}")

    CLEAN_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(RAW_DATA_PATH)

    missing_columns = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing_columns:
        raise ValueError(f"Faltan columnas obligatorias: {missing_columns}")

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna(subset=["Date"])
    df = df.drop_duplicates(subset=["Date"])
    df = df.sort_values("Date")

    numeric_columns = [column for column in REQUIRED_COLUMNS if column != "Date"]
    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=numeric_columns)
    df = df[df["High"] >= df["Low"]]
    df = df[df["Close"] > 0]
    df = df[df["Volume"] >= 0]

    if len(df) < 500:
        raise ValueError("El dataset limpio tiene menos de 500 registros; no es suficiente para LSTM.")

    df.to_csv(CLEAN_DATA_PATH, index=False)
    return CLEAN_DATA_PATH


if __name__ == "__main__":
    clean_nasdaq_data()
