# Plan de desarrollo

## Fase 1: Pipeline base

- Descargar datos históricos de `^IXIC` desde Yahoo Finanzas.
- Limpiar columnas obligatorias: `Date`, `Open`, `High`, `Low`, `Close`, `Volume`.
- Validar consistencia básica: fechas, nulos, duplicados, precios positivos.

## Fase 2: Modelo LSTM base

- Usar `Close` como variable objetivo inicial.
- Crear ventanas temporales para LSTM; la configuración productiva final usa 30 días.
- Dividir cronológicamente en 70% entrenamiento, 15% validación y 15% prueba.
- Entrenar arquitectura LSTM base.

## Fase 3: Evaluación

- Completado: calcular MAE, MSE, RMSE y MAPE.
- Completado: guardar resultados en `docs/08_resultados_validacion.md`.
- Completado: registrar cada corrida en `docs/experiments_log.csv`.

## Fase 4: Dashboard

- Mostrar histórico de `^IXIC`.
- Mostrar última predicción.
- Mostrar métricas y experimentos registrados.
- Incluir advertencia financiera.

## Fase 5: Mejora experimental

- Completado: comparar ventanas de 30, 60 y 90 días.
- Completado: comparar periodos histórico completo, 2000-2026 y 2009-2026 con ventana de 60 días.
- Completado: comparar ventanas 30, 60 y 90 días para el mejor periodo identificado, 2009-2026.
- Evaluar modelo univariable contra modelo multivariable.
- Completado: promover la mejor configuración experimental (`post_crisis`, ventana 30, 20 épocas) como modelo productivo reentrenado con scaler propio y metadata.
