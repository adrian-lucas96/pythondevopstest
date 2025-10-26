# API de Gestión de Tareas

Una aplicación web sencilla desarrollada en Python con Flask para gestionar tareas.

## Funcionalidades

- ✅ Listar tareas
- ✅ Crear nuevas tareas
- ✅ Actualizar tareas existentes
- ✅ Eliminar tareas
- ✅ Health check

## Instalación

1. Instalar dependencias:
```bash
pip install -r requirements.txt
```

2. Ejecutar la aplicación:
```bash
python app.py
```

3. La aplicación estará disponible en: http://localhost:5000

## Swagger UI

La documentación interactiva de la API está disponible en: http://localhost:5000/docs/

## API Endpoints

- `GET /` - Información de la API
- `GET /health` - Health check
- `GET /api/tasks/` - Listar todas las tareas
- `POST /api/tasks/` - Crear nueva tarea
- `GET /api/tasks/<id>` - Obtener tarea específica
- `PUT /api/tasks/<id>` - Actualizar tarea
- `DELETE /api/tasks/<id>` - Eliminar tarea

## Ejecutar Tests

```bash
pytest
```