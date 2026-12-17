from fastapi.testclient import TestClient
import main

# Crée une instance de TestClient pour l'API FastAPI
client = TestClient(main.app)

def test_add():
    response = client.post("/add/", json={"num1": 5, "num2": 3})
    assert response.status_code == 200
    assert response.json() == {"result": 8}

def test_subtract():
    response = client.post("/subtract/", json={"num1": 5, "num2": 3})
    assert response.status_code == 200
    assert response.json() == {"result": 2}

def test_multiply():
    response = client.post("/multiply/", json={"num1": 5, "num2": 3})
    assert response.status_code == 200
    assert response.json() == {"result": 15}

def test_divide():
    response = client.post("/divide/", json={"num1": 6, "num2": 3})
    assert response.status_code == 200
    assert response.json() == {"result": 2}
    
def test_divide_by_zero():
    response = client.post("/divide/", json={"num1": 5, "num2": 0})
    assert response.status_code == 400

