# Publicación y sustentación pública

## Objetivo de publicación

Compartir públicamente una visualización web del proyecto **NASDAQ LSTM Projection**, mostrando los resultados del modelo LSTM para el índice NASDAQ Composite (`^IXIC`).

El sitio público no entrena el modelo. Solo visualiza resultados ya generados por el pipeline Python.

## Arquitectura pública

```text
Yahoo Finanzas
  ↓
Pipeline Python local
  ↓
Modelo LSTM entrenado
  ↓
Resultados estáticos
  ↓
Frontend React/TanStack
  ↓
Vercel
```

## Qué se comparte al público

- Dashboard web.
- Métricas del modelo.
- Comparación experimental.
- Predicción final.
- Explicación del proceso TO-BE.
- Arquitectura conceptual.
- Advertencia financiera.

## Qué no se comparte como servicio en tiempo real

- No se entrena el modelo en Vercel.
- No se consulta Yahoo Finanzas en tiempo real desde el frontend.
- No se ejecuta TensorFlow en el navegador.
- No se ofrece recomendación financiera.

## Configuración para Vercel

En Vercel, importar el repositorio desde GitHub y configurar:

```text
Root Directory: frontend
Install Command: npm install
Build Command: npm run build
Output Directory: autodetect
```

Si Vercel solicita un output manual, probar:

```text
.output/public
```

## Guion corto para explicación

> Este dashboard presenta una visualización pública de un modelo LSTM entrenado para proyectar el índice NASDAQ Composite (`^IXIC`). Los datos históricos provienen de Yahoo Finanzas. El modelo fue entrenado localmente en Python y el frontend en Vercel solo muestra los resultados ya calculados.

> Se probaron distintos periodos históricos y ventanas temporales. La mejor configuración fue el periodo post-crisis, desde 2009 hasta 2026, con una ventana temporal de 30 días. El modelo productivo obtuvo un RMSE de 620.5126 y un MAPE de 2.4801%.

> La predicción final proyecta un cierre de 25,150.2250 frente a un último cierre real de 25,888.8398, lo que representa una variación aproximada de -2.8530% y una tendencia bajista.

> Esta proyección no constituye recomendación financiera. Es una estimación académica basada únicamente en datos históricos.

## Checklist antes de compartir

- [ ] Subir el repositorio a GitHub.
- [ ] Verificar que `frontend/node_modules` no se suba.
- [ ] Verificar que `.venv` no se suba.
- [ ] Verificar que los datos públicos estén en `frontend/src/lib/project-data.ts`.
- [ ] Importar el repo en Vercel.
- [ ] Configurar `Root Directory: frontend`.
- [ ] Ejecutar deploy.
- [ ] Abrir la URL pública.
- [ ] Probar en celular y escritorio.
- [ ] Compartir la URL pública.
