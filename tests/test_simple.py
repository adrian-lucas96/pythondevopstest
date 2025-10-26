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
    
def test_health_check(client):
    """Test del health check"""
    response = client.get('/health')
    assert response.status_code == 200
    
def test_get_tasks(client):
    """Test para obtener todas las tareas"""
    response = client.get('/api/tasks')
    assert response.status_code == 200

def test_create_task(client):
    """Test para crear una nueva tarea"""
    response = client.post('/api/tasks', 
                          json={"title": "Nueva tarea"},
                          content_type='application/json')
    assert response.status_code == 201