# Modelo LSTM

## Entrada

Secuencias temporales del cierre diario del NASDAQ Composite (`^IXIC`).

## Salida

Valor proyectado del índice para el siguiente periodo.

## Arquitectura base

```text
LSTM 50
Dropout 0.2
LSTM 50
Dropout 0.2
Dense 25
Dense 1
```

## Parámetros productivos finales

- Periodo de entrenamiento: `post_crisis`, desde 2009-01-01
- Ventana temporal: 30 días
- Épocas: 20
- Batch size: 32
- Optimizador: Adam
- Función de pérdida: MSE

La configuración productiva fue seleccionada desde `models/experiments/experiment_results.csv` por menor RMSE y luego menor MAPE. Como los modelos experimentales no tenían scaler persistido por corrida, el modelo productivo se reentrenó con la misma configuración ganadora y guardó metadata en `models/model_metadata.json`.

## Validación temporal

La división de datos no es aleatoria. Se respeta el orden cronológico:

- 70% entrenamiento
- 15% validación
- 15% prueba

Esto evita contaminación de datos futuros hacia el entrenamiento.

## Registro de experimentos

Cada entrenamiento guarda métricas en:

```text
docs/08_resultados_validacion.md
docs/experiments_log.csv
models/model_metadata.json
```
