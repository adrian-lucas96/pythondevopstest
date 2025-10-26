from flask import Flask
from flask_restx import Api, Resource, fields

app = Flask(__name__)
api = Api(
    app,
    version='1.0',
    title='API de Gestión de Tareas',
    description='Una API simple para gestionar tareas - Demo DevOps',
    doc='/docs/'  # Swagger UI estará en /docs/
)

# Namespace para organizar los endpoints
ns = api.namespace('api/tasks', description='Operaciones con tareas')

# Modelos para Swagger
task_model = api.model('Task', {
    'id': fields.Integer(readonly=True, description='ID único de la tarea'),
    'title': fields.String(required=True, description='Título de la tarea'),
    'completed': fields.Boolean(description='Estado de la tarea')
})

task_input = api.model('TaskInput', {
    'title': fields.String(required=True, description='Título de la tarea'),
    'completed': fields.Boolean(description='Estado de la tarea', default=False)
})

# Datos de ejemplo para la demo
tasks = [
    {"id": 1, "title": "Implementar autenticación", "completed": False},
    {"id": 2, "title": "Crear dashboard", "completed": True},
    {"id": 3, "title": "Optimizar base de datos", "completed": False}
]

@api.route('/')
class Home(Resource):
    def get(self):
        """Información de la API"""
        return {
            "message": "API de Gestión de Tareas",
            "version": "1.0.0", 
            "status": "running",
            "docs": "/docs/"
        }

@api.route('/health')
class Health(Resource):
    def get(self):
        """Health check endpoint"""
        return {"status": "healthy"}

@ns.route('/')
class TaskList(Resource):
    @ns.marshal_list_with(task_model)
    def get(self):
        """Obtener todas las tareas"""
        return tasks
    
    @ns.expect(task_input)
    @ns.marshal_with(task_model, code=201)
    def post(self):
        """Crear una nueva tarea"""
        data = api.payload
        
        if not data or 'title' not in data:
            api.abort(400, "El campo 'title' es requerido")
        
        new_task = {
            "id": max([task["id"] for task in tasks]) + 1 if tasks else 1,
            "title": data["title"],
            "completed": data.get("completed", False)
        }
        
        tasks.append(new_task)
        return new_task, 201

@ns.route('/<int:task_id>')
@ns.param('task_id', 'ID de la tarea')
class Task(Resource):
    @ns.marshal_with(task_model)
    def get(self, task_id):
        """Obtener una tarea específica"""
        task = next((task for task in tasks if task["id"] == task_id), None)
        if not task:
            api.abort(404, "Tarea no encontrada")
        return task
    
    @ns.expect(task_input)
    @ns.marshal_with(task_model)
    def put(self, task_id):
        """Actualizar una tarea existente"""
        task = next((task for task in tasks if task["id"] == task_id), None)
        if not task:
            api.abort(404, "Tarea no encontrada")
        
        data = api.payload
        if not data:
            api.abort(400, "No se proporcionaron datos")
        
        task.update({
            "title": data.get("title", task["title"]),
            "completed": data.get("completed", task["completed"])
        })
        
        return task
    
    def delete(self, task_id):
        """Eliminar una tarea"""
        global tasks
        task = next((task for task in tasks if task["id"] == task_id), None)
        if not task:
            api.abort(404, "Tarea no encontrada")
        
        tasks = [task for task in tasks if task["id"] != task_id]
        return {"message": "Tarea eliminada correctamente"}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)