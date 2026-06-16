"""Flujo principal del proyecto NASDAQ LSTM Projection."""

from src.data.download_data import download_nasdaq_data
from src.data.clean_data import clean_nasdaq_data
from src.models.train import train_lstm_model
from src.models.predict import generate_prediction


def main() -> None:
    """Ejecuta el pipeline completo: descarga, limpieza, entrenamiento y predicción."""
    download_nasdaq_data()
    clean_nasdaq_data()
    train_lstm_model()
    generate_prediction()


if __name__ == "__main__":
    main()
