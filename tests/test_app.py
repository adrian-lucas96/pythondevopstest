import pytest
from app import app

@pytest.fixture
def client():
    """Cliente de prueba para Flask"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home_endpoint(client):
    """Test del endpoint principal"""
    response = client.get('/')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert 'message' in data
    assert 'version' in data
    assert data['status'] == 'running'

def test_health_check(client):
    """Test del health check endpoint"""
    response = client.get('/health')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert data['status'] == 'healthy'
    assert 'timestamp' in data

def test_get_tasks(client):
    """Test para obtener todas las tareas"""
    response = client.get('/api/tasks')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert 'tasks' in data
    assert 'total' in data
    assert isinstance(data['tasks'], list)

def test_create_task(client):
    """Test para crear una nueva tarea"""
    new_task = {
        "title": "Test Task",
        "completed": False
    }
    
    response = client.post('/api/tasks', 
                          data=json.dumps(new_task),
                          content_type='application/json')
    
    assert response.status_code == 201
    
    data = json.loads(response.data)
    assert data['title'] == 'Test Task'
    assert data['completed'] == False
    assert 'id' in data

def test_create_task_missing_title(client):
    """Test crear tarea sin título (debe fallar)"""
    invalid_task = {"completed": False}
    
    response = client.post('/api/tasks',
                          data=json.dumps(invalid_task),
                          content_type='application/json')
    
    assert response.status_code == 400
    
    data = json.loads(response.data)
    assert 'error' in data

def test_update_task(client):
    """Test para actualizar una tarea existente"""
    # Primero crear una tarea
    new_task = {"title": "Update Test Task"}
    response = client.post('/api/tasks',
                          data=json.dumps(new_task),
                          content_type='application/json')
    
    created_task = json.loads(response.data)
    task_id = created_task['id']
    
    # Actualizar la tarea
    update_data = {
        "title": "Updated Task",
        "completed": True
    }
    
    response = client.put(f'/api/tasks/{task_id}',
                         data=json.dumps(update_data),
                         content_type='application/json')
    
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert data['title'] == 'Updated Task'
    assert data['completed'] == True

def test_update_nonexistent_task(client):
    """Test actualizar tarea que no existe"""
    update_data = {"title": "Nonexistent Task"}
    
    response = client.put('/api/tasks/9999',
                         data=json.dumps(update_data),
                         content_type='application/json')
    
    assert response.status_code == 404

def test_delete_task(client):
    """Test para eliminar una tarea"""
    # Crear una tarea para eliminar
    new_task = {"title": "Delete Test Task"}
    response = client.post('/api/tasks',
                          data=json.dumps(new_task),
                          content_type='application/json')
    
    created_task = json.loads(response.data)
    task_id = created_task['id']
    
    # Eliminar la tarea
    response = client.delete(f'/api/tasks/{task_id}')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert 'message' in data

def test_delete_nonexistent_task(client):
    """Test eliminar tarea que no existe"""
    response = client.delete('/api/tasks/9999')
    assert response.status_code == 404