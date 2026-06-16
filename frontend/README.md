# NASDAQ LSTM Frontend

Frontend generado con Lovable para visualizar el proyecto **NASDAQ LSTM Projection**.

> Nota: Lovable generó una app React con TanStack Start/Vite, no Next.js puro. Aun así puede desplegarse en Vercel como frontend web si se configura desde el directorio `frontend`.

## Datos conectados

Los valores reales del pipeline están centralizados en:

```text
src/lib/project-data.ts
```

Incluye:

- predicción final
- métricas productivas
- comparación experimental
- cierres históricos anuales reales del NASDAQ Composite

## Desarrollo local

```bash
npm install
npm run dev
```

## Deploy en Vercel

Configurar el proyecto en Vercel usando:

```text
Root Directory: frontend
Install Command: npm install
Build Command: npm run build
Output Directory: .output/public
```

Si Vercel detecta otro output automáticamente por TanStack Start, usar el valor sugerido por el build.

Ver detalles en:

```text
VERCEL.md
```
