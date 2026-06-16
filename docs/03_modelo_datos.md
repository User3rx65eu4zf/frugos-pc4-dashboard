# Modelo de datos conceptual

## Entidades

- Índice financiero
- Precio histórico
- Dataset
- Modelo LSTM
- Predicción
- Experimento

## Relación conceptual

```text
IndiceFinanciero 1 ── N PrecioHistorico
IndiceFinanciero 1 ── N Dataset
Dataset 1 ── N ModeloLSTM
ModeloLSTM 1 ── N Prediccion
ModeloLSTM 1 ── N Experimento
```
