# NASDAQ LSTM Projection

Sistema académico de proyección del índice **NASDAQ Composite (`^IXIC`)** usando un modelo de redes neuronales **LSTM** entrenado con datos históricos diarios obtenidos desde Yahoo Finanzas.

## Objetivo

Construir un flujo reproducible para descargar, limpiar, preparar, entrenar, evaluar y visualizar proyecciones del índice NASDAQ Composite hasta 2026.

## Fuente de datos

- Instrumento: NASDAQ Composite Index
- Símbolo: `^IXIC`
- Fuente: Yahoo Finanzas
- URL de referencia: https://es-us.finanzas.yahoo.com/quote/%5EIXIC/history/
- Frecuencia: diaria

## Estructura

```text
data/          Datos crudos, procesados y predicciones
docs/          Documentación funcional, técnica y resultados
models/        Modelos entrenados y artefactos de escalado
notebooks/     Exploración y experimentos
src/           Código fuente modular
```

## Ejecución prevista

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
.\.venv\Scripts\streamlit.exe run dashboard/app.py --server.headless true
```

## Archivos principales

- `src/config.py`: configuración centralizada del proyecto.
- `src/data/download_data.py`: descarga histórica de `^IXIC`.
- `src/data/clean_data.py`: limpieza y validación básica.
- `src/data/preprocess_data.py`: ventanas temporales y split cronológico.
- `src/models/train.py`: entrenamiento LSTM y registro de métricas.
- `src/models/predict.py`: predicción del siguiente periodo.
- `src/models/promote_best_experiment.py`: selección del mejor experimento por RMSE/MAPE y promoción productiva con scaler propio.
- `dashboard/app.py`: visualización Streamlit.

## Modelo productivo final

- Configuración seleccionada: periodo `post_crisis`, ventana de 30 días, 20 épocas y batch size 32.
- Criterio de selección: menor RMSE y luego menor MAPE en `models/experiments/experiment_results.csv`.
- Artefactos productivos: `models/lstm_nasdaq_ixic.keras`, `models/nasdaq_ixic_scaler.joblib` y `models/model_metadata.json`.
- Métricas productivas: RMSE 620.5126 y MAPE 2.4801% sobre la partición de prueba del modelo final.
- Predicción final generada: 25150.2250 para el siguiente periodo posterior al 2026-06-12, con tendencia bajista.

## Resultados generados

- `data/raw/nasdaq_ixic_historical.csv`
- `data/processed/nasdaq_ixic_clean.csv`
- `models/lstm_nasdaq_ixic.keras`
- `models/nasdaq_ixic_scaler.joblib`
- `models/model_metadata.json`
- `data/predictions/nasdaq_predictions.csv`
- `docs/08_resultados_validacion.md`
- `docs/experiments_log.csv`

## Advertencia financiera

Las proyecciones generadas son estimaciones basadas únicamente en datos históricos. No constituyen recomendación financiera, asesoría de inversión ni garantía de resultados futuros.

## Frontend público

El dashboard público está en:

```text
frontend/
```

Fue generado con Lovable como una app React/TanStack Start/Vite y está preparado para desplegarse en Vercel.

Guías:

```text
frontend/VERCEL.md
GITHUB_VERCEL_STEPS.md
docs/11_publicacion_y_sustentacion.md
```
