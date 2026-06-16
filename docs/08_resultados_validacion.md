# Resultados de validación

## Modelo productivo actual

- Símbolo: ^IXIC
- Fuente: Yahoo Finanzas
- Periodo seleccionado: post_crisis
- Periodo: 2009-01-02 a 2026-06-12
- Ventana temporal: 30
- Épocas: 20
- Batch size: 32
- Train/Val/Test: 3050/654/654
- MAE: 497.1746
- MSE: 385035.8371
- RMSE: 620.5126
- MAPE: 2.4801%
- Artefacto: `models/lstm_nasdaq_ixic.keras`
- Scaler: `models/nasdaq_ixic_scaler.joblib`
- Metadata: `models/model_metadata.json`

## Predicción final

- Archivo: `data/predictions/nasdaq_predictions.csv`
- Última fecha observada: 2026-06-12
- Último cierre: 25888.8398
- Cierre proyectado siguiente: 25150.2250
- Variación proyectada: -2.8530%
- Tendencia: bajista

## Comparación experimental

Los experimentos se evaluaron con split cronológico 70% entrenamiento, 15% validación y 15% prueba. Para evitar fuga de datos, el scaler se ajustó solo con el tramo de entrenamiento. La selección final se hizo desde `models/experiments/experiment_results.csv`, ordenando por menor RMSE y luego menor MAPE.

| Periodo | Rango evaluado | Ventana | Épocas | Batch | Train | Val | Test | MAE | MSE | RMSE | MAPE | Artefacto |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| full | 1971-02-05 a 2026-06-12 | 60 | 20 | 32 | 9726 | 2084 | 2085 | 1908.7454 | 7113125.2686 | 2667.0443 | 11.3901% | `models/experiments/lstm_full_w60_e20_20260616_074942.keras` |
| modern | 2000-01-03 a 2026-06-12 | 60 | 20 | 32 | 4613 | 989 | 989 | 2005.6204 | 6490291.4714 | 2547.6050 | 10.3277% | `models/experiments/lstm_modern_w60_e20_20260616_075029.keras` |
| post_crisis | 2009-01-02 a 2026-06-12 | 60 | 20 | 32 | 3029 | 649 | 650 | 643.5451 | 578877.4497 | 760.8400 | 3.2168% | `models/experiments/lstm_post_crisis_w60_e20_20260616_075102.keras` |
| post_crisis | 2009-01-02 a 2026-06-12 | 30 | 20 | 32 | 3050 | 654 | 654 | 534.2292 | 451104.3562 | 671.6430 | 2.6282% | `models/experiments/lstm_post_crisis_w30_e20_20260616_075130.keras` |
| post_crisis | 2009-01-02 a 2026-06-12 | 90 | 20 | 32 | 3008 | 645 | 645 | 614.5386 | 523863.4436 | 723.7841 | 3.0760% | `models/experiments/lstm_post_crisis_w90_e20_20260616_075205.keras` |

## Conclusión

La mejor configuración experimental por RMSE y luego MAPE fue `post_crisis` con ventana de 30 días: RMSE 671.6430 y MAPE 2.6282%. Como los experimentos no persistieron un scaler asociado por modelo, el artefacto productivo se regeneró reentrenando esa misma configuración con preprocesamiento sin fuga de datos y guardando modelo, scaler y metadata consistentes.
