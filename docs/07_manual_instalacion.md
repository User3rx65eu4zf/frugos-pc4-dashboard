# Manual de instalación

## Requisitos

- Python 3.10 o superior
- pip

## Instalación

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecución

```bash
python main.py
streamlit run dashboard/app.py
```

## Archivos generados

```text
data/raw/nasdaq_ixic_historical.csv
data/processed/nasdaq_ixic_clean.csv
models/lstm_nasdaq_ixic.keras
models/nasdaq_ixic_scaler.joblib
models/model_metadata.json
data/predictions/nasdaq_predictions.csv
docs/08_resultados_validacion.md
docs/experiments_log.csv
```
