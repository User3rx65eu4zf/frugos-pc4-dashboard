# Sustentación

## Slide 1: Título

Proyección del NASDAQ Composite (`^IXIC`) con redes neuronales LSTM.

Mensaje: el proyecto demuestra un pipeline completo y reproducible de ciencia de datos aplicado a una serie temporal financiera real.

## Slide 2: Problema

Las series financieras son ruidosas, no lineales y difíciles de proyectar. El reto no es adivinar el mercado, sino construir un proceso controlado para preparar datos, entrenar, evaluar y comunicar resultados con límites claros.

## Slide 3: Objetivo

Desarrollar un modelo LSTM para proyectar el cierre del NASDAQ Composite usando datos históricos diarios de Yahoo Finanzas y visualizar los resultados en un dashboard Streamlit.

## Slide 4: Datos

- Instrumento: NASDAQ Composite Index.
- Símbolo: `^IXIC`.
- Fuente: Yahoo Finanzas.
- Dataset crudo: 13,956 registros, 1971-02-05 a 2026-06-15.
- Dataset limpio usado: 13,955 registros, 1971-02-05 a 2026-06-12.
- Variable objetivo: `Close`.

## Slide 5: Proceso TO-BE

1. Descargar histórico.
2. Limpiar y validar datos.
3. Crear ventanas temporales.
4. Separar Train/Val/Test cronológicamente.
5. Escalar con datos de entrenamiento.
6. Entrenar configuraciones LSTM.
7. Seleccionar por RMSE y MAPE.
8. Publicar modelo, predicción y dashboard.

## Slide 6: Arquitectura

- `data/`: datos crudos, limpios y predicciones.
- `src/data/`: descarga, limpieza y preprocesamiento.
- `src/models/`: entrenamiento, experimentos, promoción y predicción.
- `src/evaluation/`: métricas y comparación experimental.
- `dashboard/app.py`: visualización Streamlit.
- `docs/`: documentación técnica y resultados.

## Slide 7: Modelo LSTM

- Modelo de red recurrente para secuencias temporales.
- Entrada: ventanas de cierres históricos.
- Salida: cierre estimado del siguiente periodo.
- Split cronológico: evita mezclar futuro con pasado.
- Scaler ajustado solo con entrenamiento para reducir fuga de datos.

## Slide 8: Experimentos

| Periodo | Ventana | RMSE | MAPE |
|---|---:|---:|---:|
| full | 60 | 2667.0443 | 11.3901% |
| modern | 60 | 2547.6050 | 10.3277% |
| post_crisis | 60 | 760.8400 | 3.2168% |
| post_crisis | 30 | 671.6430 | 2.6282% |
| post_crisis | 90 | 723.7841 | 3.0760% |

Conclusión: el mejor experimento fue `post_crisis` con ventana de 30 días.

## Slide 9: Modelo productivo final

- Periodo seleccionado: `post_crisis`, 2009-01-02 a 2026-06-12.
- Ventana: 30 días.
- Épocas: 20.
- Batch size: 32.
- Train/Val/Test: 3050/654/654.
- Métricas finales del artefacto productivo: RMSE 620.5126 y MAPE 2.4801%.

## Slide 10: Predicción final

- Última fecha observada: 2026-06-12.
- Último cierre: 25,888.8398.
- Cierre proyectado siguiente: 25,150.2250.
- Variación proyectada: -2.8530%.
- Tendencia: bajista.

## Slide 11: Dashboard

El dashboard presenta:

- Serie histórica del índice.
- Última predicción generada.
- Métricas de validación.
- Registro de experimentos.
- Advertencia financiera visible.

Validación técnica: `streamlit run dashboard/app.py --server.headless true` arrancó correctamente con los artefactos finales.

## Slide 12: Limitaciones

- Solo usa precio histórico del índice.
- No incorpora noticias, fundamentos, tasas, inflación ni volatilidad externa.
- El mercado puede cambiar de régimen y romper patrones aprendidos.
- El modelo es académico; no debe usarse como recomendación financiera.

## Slide 13: Conclusión

El proyecto cumple el objetivo: integra datos reales, preprocesamiento, entrenamiento LSTM, comparación experimental, promoción de modelo, predicción final, dashboard y documentación. El resultado más importante no es prometer exactitud financiera, sino demostrar un proceso reproducible y evaluable.

## Slide 14: Advertencia final

Las predicciones son estimaciones históricas y no constituyen asesoría financiera, recomendación de inversión ni garantía de resultados futuros.
