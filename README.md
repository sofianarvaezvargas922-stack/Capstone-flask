# Proyecto Capstone — API Flask

Pequeña API Flask con dos endpoints básicos.

Endpoints
- `GET /info` — Devuelve metadatos de la app.
- `POST /mensaje` — Envía JSON con `{ "mensaje": "tu texto" }` y recibe una confirmación.

Requisitos
- Python 3.8+
- Dependencias en `requirements.txt`.

Instalación
```bash
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

Ejecutar la aplicación
```bash
# Desde la raíz del proyecto
python3 app.py
```

Despliegue
 - El proyecto incluye un `Procfile` y `gunicorn` en `requirements.txt` para desplegar en plataformas compatibles (Heroku, Render, Railway, etc.).
 - El `Procfile` usa: `web: gunicorn --bind 0.0.0.0:$PORT app:app` (ajusta el número de workers según la plataforma).

Si el puerto 5000 está en uso, arranca en otro puerto (ej. 5001):
```bash
export FLASK_APP=app.py
python3 -m flask run --port 5001
```

Ejecutar tests
```bash
pytest -q
```

Notas
- El archivo `app.py` está en la raíz con la implementación que proporcionaste.
- Si quieres que cambie el `app.run(...)` para aceptar un puerto por variable de entorno, lo implemento.
# Capstone-flask
