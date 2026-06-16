# Informe general final

## Proyecto

Sistema académico de proyección del índice NASDAQ Composite (`^IXIC`) mediante una red neuronal LSTM entrenada con datos históricos diarios de Yahoo Finanzas.

## Objetivo general

Construir un flujo reproducible para descargar, limpiar, preparar, entrenar, evaluar y visualizar una proyección de corto plazo del NASDAQ Composite hasta 2026.

## Alcance

El proyecto trabaja únicamente con el índice `^IXIC`. No predice acciones individuales, no incorpora noticias, variables macroeconómicas ni análisis fundamental, y no emite recomendaciones de compra o venta.

## Fuente y rango de datos

- Fuente: Yahoo Finanzas.
- URL de referencia: https://es-us.finanzas.yahoo.com/quote/%5EIXIC/history/
- Frecuencia: diaria.
- Dataset crudo: 13,956 registros, desde 1971-02-05 hasta 2026-06-15.
- Dataset limpio usado por el dashboard y el modelo final: 13,955 registros, desde 1971-02-05 hasta 2026-06-12.
- Variable objetivo: `Close`.

## Proceso aplicado

1. Descarga del histórico diario de `^IXIC`.
2. Limpieza y validación básica de datos.
3. Transformación de la serie en ventanas temporales.
4. Separación cronológica de entrenamiento, validación y prueba.
5. Escalado con `MinMaxScaler` ajustado solo sobre entrenamiento para evitar fuga de datos.
6. Entrenamiento y comparación de configuraciones LSTM.
7. Selección del mejor experimento por menor RMSE y luego menor MAPE.
8. Promoción del modelo productivo, generación de predicción final y visualización en Streamlit.

## Experimentos ejecutados

| Periodo | Rango evaluado | Ventana | Train | Val | Test | MAE | RMSE | MAPE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| full | 1971-02-05 a 2026-06-12 | 60 | 9726 | 2084 | 2085 | 1908.7454 | 2667.0443 | 11.3901% |
| modern | 2000-01-03 a 2026-06-12 | 60 | 4613 | 989 | 989 | 2005.6204 | 2547.6050 | 10.3277% |
| post_crisis | 2009-01-02 a 2026-06-12 | 60 | 3029 | 649 | 650 | 643.5451 | 760.8400 | 3.2168% |
| post_crisis | 2009-01-02 a 2026-06-12 | 30 | 3050 | 654 | 654 | 534.2292 | 671.6430 | 2.6282% |
| post_crisis | 2009-01-02 a 2026-06-12 | 90 | 3008 | 645 | 645 | 614.5386 | 723.7841 | 3.0760% |

## Modelo final seleccionado

- Configuración seleccionada: `post_crisis`, ventana de 30 días, 20 épocas y batch size 32.
- Criterio de selección experimental: menor RMSE y luego menor MAPE.
- Mejor experimento: RMSE 671.6430 y MAPE 2.6282%.
- Artefacto experimental de referencia: `models/experiments/lstm_post_crisis_w30_e20_20260616_075130.keras`.
- Artefactos productivos: `models/lstm_nasdaq_ixic.keras`, `models/nasdaq_ixic_scaler.joblib` y `models/model_metadata.json`.
- Nota de promoción: el modelo productivo fue reentrenado con la configuración ganadora porque los experimentos no persistieron un scaler asociado por modelo.

## Métricas del modelo productivo

El artefacto final reentrenado reporta las siguientes métricas sobre su partición de prueba:

- MAE: 497.1746.
- MSE: 385,035.8371.
- RMSE: 620.5126.
- MAPE: 2.4801%.
- Muestras Train/Val/Test: 3050/654/654.

## Predicción final

- Última fecha observada en el dataset limpio: 2026-06-12.
- Último cierre observado: 25,888.8398.
- Cierre proyectado para el siguiente periodo: 25,150.2250.
- Variación proyectada: -2.8530%.
- Tendencia proyectada: bajista.
- Archivo generado: `data/predictions/nasdaq_predictions.csv`.

## Dashboard

El dashboard Streamlit muestra el histórico limpio, la predicción final, las métricas de validación y el registro de experimentos. Fue validado con `streamlit run dashboard/app.py --server.headless true` usando el entorno `.venv` y arrancó correctamente con los artefactos finales.

## Limitaciones

- El modelo usa exclusivamente precios históricos del índice; no incorpora eventos externos ni variables explicativas adicionales.
- La LSTM aprende patrones pasados, pero el mercado financiero puede cambiar de régimen abruptamente.
- El resultado depende del rango temporal, tamaño de ventana, partición cronológica y condiciones del entrenamiento.
- La predicción representa un ejercicio académico de serie temporal, no una señal operativa.

## Advertencia financiera

Las proyecciones generadas son estimaciones basadas únicamente en datos históricos. No constituyen recomendación financiera, asesoría de inversión, promesa de rentabilidad ni garantía de resultados futuros. Cualquier decisión financiera real requiere análisis profesional independiente y gestión de riesgo.
