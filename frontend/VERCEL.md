# Deploy en Vercel

Este frontend fue generado con Lovable como una app **React + TanStack Start/Vite**. No es Next.js puro, pero puede desplegarse como aplicación web en Vercel si se configura desde el directorio `frontend`.

## Configuración recomendada

En Vercel, crear/importar el proyecto apuntando a este repositorio y configurar:

```text
Root Directory: frontend
Install Command: npm install
Build Command: npm run build
```

Para el directorio de salida, primero usar autodetección de Vercel. Si Vercel solicita un output directory manual, probar:

```text
Output Directory: .output/public
```

TanStack Start/Nitro puede ajustar el output según el preset usado por el plugin de Lovable, por eso conviene respetar la autodetección cuando sea posible.

## Validación local realizada

Se verificó sin ejecutar build local:

```bash
npm install
npm run lint
npx tsc --noEmit
npm run dev -- --host 127.0.0.1 --port 57077
```

Resultado:

```text
Dev server: 200 OK
TypeScript: OK
Lint: OK
```

## Datos usados por el frontend

Los datos reales del modelo están centralizados en:

```text
src/lib/project-data.ts
```

Incluyen:

- Predicción final del índice `^IXIC`.
- Métricas productivas del modelo LSTM.
- Comparación experimental.
- Cierres históricos anuales reales usados para la visualización.

## Advertencia

El frontend solo visualiza resultados. No entrena el modelo LSTM ni consulta Yahoo Finanzas en tiempo real.
