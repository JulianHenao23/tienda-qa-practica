import pytest
import requests 

BASE = "http://127.0.0.1:5000/api"

@pytest.fixture(autouse=True)
def limpiar_datos():
    requests.post(f"{BASE}/reset")   # para que se limpie la base de datos antes de cada prueba 


@pytest.fixture
def usuario_registrado():
    datos = {"email": "qa@correo.com", "password": "contra123"}
    requests.post(f"{BASE}/register", json=datos)
    return datos


@pytest.fixture
def token():
    datos = {"email": "qa@correo.com", "password": "clave123"}   # registra un usuario, entra y te devuelve la llave
    requests.post(f"{BASE}/register", json=datos)
    r = requests.post(f"{BASE}/login", json=datos)
    return r.json()["token"]
