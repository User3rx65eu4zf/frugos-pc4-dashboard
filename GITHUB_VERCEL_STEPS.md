# Pasos para subir a GitHub y publicar en Vercel

## 1. Crear repositorio en GitHub

Crear un repositorio nuevo, por ejemplo:

```text
nasdaq-lstm-projection
```

## 2. Inicializar Git localmente

Desde la raíz del proyecto:

```bash
git init
git add .
git commit -m "feat: add NASDAQ LSTM projection project"
```

## 3. Conectar con GitHub

Reemplazar la URL por la de tu repo:

```bash
git branch -M main
git remote add origin https://github.com/TU_USUARIO/nasdaq-lstm-projection.git
git push -u origin main
```

## 4. Importar en Vercel

En Vercel:

1. New Project.
2. Importar el repo de GitHub.
3. Configurar:

```text
Root Directory: frontend
Install Command: npm install
Build Command: npm run build
Output Directory: autodetect
```

Si Vercel pide output manual:

```text
.output/public
```

## Si Vercel detecta Python por error

Este repositorio tiene un `main.py` en la raíz para el pipeline Python. Si Vercel intenta desplegar Python en lugar del frontend, usar la configuración incluida en:

```text
vercel.json
```

Esa configuración fuerza a Vercel a instalar y construir desde `frontend`.

## 5. Compartir

Vercel generará una URL pública similar a:

```text
https://nasdaq-lstm-projection.vercel.app
```

Esa es la URL para compartir con el público.
