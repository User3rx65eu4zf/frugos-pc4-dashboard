# Arquitectura

```text
Yahoo Finanzas
     ↓
Módulo de descarga
     ↓
Dataset crudo
     ↓
Limpieza y preprocesamiento
     ↓
Modelo LSTM
     ↓
Evaluación
     ↓
Dashboard / Reporte
```

## Componentes internos

- Código Python
- Dataset local
- Modelo entrenado
- Dashboard Streamlit
- Documentación

## Componente externo

- Yahoo Finanzas

## Configuración centralizada

Los parámetros principales del proyecto se definen en:

```text
src/config.py
```

Incluye símbolo, fuente, fechas, ventana temporal, rutas, hiperparámetros base y ubicación de artefactos.
