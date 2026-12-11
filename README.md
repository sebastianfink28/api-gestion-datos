# API de gestión de datos

API REST con Python, FastAPI y MySQL para alta, baja y consulta de clientes.

## Cómo ejecutarlo (Windows)

Crear la base `gestion_datos` en MySQL y luego:

    python -m pip install -r requirements.txt
    set "MYSQL_PASSWORD=tu_clave"
    python -m uvicorn main:app --reload

Documentación: http://127.0.0.1:8000/docs
