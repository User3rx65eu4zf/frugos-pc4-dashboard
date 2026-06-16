"""Dashboard Streamlit para visualizar el proyecto NASDAQ LSTM Projection."""

from pathlib import Path
import sys

import pandas as pd
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.visualization.plots import build_historical_chart
from src.config import CLEAN_DATA_PATH, EXPERIMENTS_LOG_PATH, METRICS_PATH, PREDICTIONS_PATH, SOURCE_NAME, SOURCE_URL, SYMBOL


st.set_page_config(page_title="NASDAQ LSTM Projection", layout="wide")
st.title("Proyección del NASDAQ Composite (^IXIC) con LSTM")

st.info(f"Fuente única: {SOURCE_NAME} — NASDAQ Composite ({SYMBOL})")
st.caption(SOURCE_URL)

if CLEAN_DATA_PATH.exists():
    historical_df = pd.read_csv(CLEAN_DATA_PATH)
    st.subheader("Histórico del índice")
    st.plotly_chart(build_historical_chart(historical_df), width="stretch")
else:
    st.warning("Todavía no existe el dataset limpio. Ejecutá primero el pipeline de datos.")

if PREDICTIONS_PATH.exists():
    st.subheader("Última predicción")
    st.dataframe(pd.read_csv(PREDICTIONS_PATH), width="stretch")

if METRICS_PATH.exists():
    st.subheader("Métricas de validación")
    st.markdown(METRICS_PATH.read_text(encoding="utf-8"))

if EXPERIMENTS_LOG_PATH.exists():
    st.subheader("Registro de experimentos")
    st.dataframe(pd.read_csv(EXPERIMENTS_LOG_PATH), width="stretch")

st.warning(
    "Las proyecciones son estimaciones basadas en datos históricos. "
    "No constituyen recomendación financiera ni garantía de resultados futuros."
)
