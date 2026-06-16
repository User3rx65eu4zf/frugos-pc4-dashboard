"""Configuración centralizada del proyecto NASDAQ LSTM Projection."""

from pathlib import Path


SYMBOL = "^IXIC"
SOURCE_NAME = "Yahoo Finanzas"
SOURCE_URL = "https://es-us.finanzas.yahoo.com/quote/%5EIXIC/history/"

START_DATE = "1971-01-01"
END_DATE = "2026-12-31"
INTERVAL = "1d"

TARGET_COLUMN = "Close"
WINDOW_SIZE = 60
TRAIN_RATIO = 0.70
VALIDATION_RATIO = 0.15
TEST_RATIO = 0.15

EPOCHS = 50
BATCH_SIZE = 32
DROPOUT = 0.2
LSTM_UNITS = 50

DATA_DIR = Path("data")
RAW_DATA_PATH = DATA_DIR / "raw" / "nasdaq_ixic_historical.csv"
CLEAN_DATA_PATH = DATA_DIR / "processed" / "nasdaq_ixic_clean.csv"
PREDICTIONS_PATH = DATA_DIR / "predictions" / "nasdaq_predictions.csv"

MODELS_DIR = Path("models")
MODEL_PATH = MODELS_DIR / "lstm_nasdaq_ixic.keras"
SCALER_PATH = MODELS_DIR / "nasdaq_ixic_scaler.joblib"
MODEL_METADATA_PATH = MODELS_DIR / "model_metadata.json"

DOCS_DIR = Path("docs")
METRICS_PATH = DOCS_DIR / "08_resultados_validacion.md"
EXPERIMENTS_LOG_PATH = DOCS_DIR / "experiments_log.csv"
