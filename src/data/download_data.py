"""Descarga de datos históricos del NASDAQ Composite (^IXIC)."""

import yfinance as yf

from src.config import END_DATE, INTERVAL, RAW_DATA_PATH, START_DATE, SYMBOL


def download_nasdaq_data():
    """Descarga datos diarios de ^IXIC desde Yahoo Finanzas y los guarda en CSV."""
    RAW_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)

    data = yf.download(
        SYMBOL,
        start=START_DATE,
        end=END_DATE,
        interval=INTERVAL,
        auto_adjust=False,
        progress=False,
    )

    if data.empty:
        raise ValueError("No se descargaron datos para ^IXIC desde Yahoo Finanzas.")

    # yfinance puede devolver columnas MultiIndex en algunas versiones.
    if hasattr(data.columns, "nlevels") and data.columns.nlevels > 1:
        data.columns = data.columns.get_level_values(0)

    data = data.reset_index()
    data.to_csv(RAW_DATA_PATH, index=False)
    return RAW_DATA_PATH


if __name__ == "__main__":
    download_nasdaq_data()
