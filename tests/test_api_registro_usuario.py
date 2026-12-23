import requests
BASE = "http://127.0.0.1:5000/api"

#funcion de ayuda (como con el patron DOM)
def registrar(correo, clave):
    return requests.post(f"{BASE}/register",
                         json={"email": correo, "password": clave})


def test_tc01_registro_con_datos_validos():
    response = requests.post(f"{BASE}/register", json={
        "email": "testuser@example.com",
        "password": "clave123"
    })
    assert response.status_code == 201


def test_tc02_registro_con_clave_vacia():
    response = requests.post(f"{BASE}/register", json={
        "email": "testuser@example.com",
        "password": ""
    })
    assert response.status_code == 400 # registro con clave vacía debería retornar un error 400


def test_tc03_registro_con_caracteres_insuficientes():
    response = requests.post(f"{BASE}/register", json={
        "email": "testuser@example.com",
        "password": "12345"
    })
    assert response.status_code == 400 # registro con clave de 5 caracteres debería retornar un error 400


def test_tc04_registro_con_caracteres_minimos():
    response = requests.post(f"{BASE}/register", json={
        "email": "testuser@example.com",
        "password": "123456"
    })
    assert response.status_code == 201 # registro con clave de 6 caracteres debería retornar un código 201


def test_tc05_registro_correo_sin_arroba():
    response = requests.post(f"{BASE}/register", json={
        "email": "testuserexample.com",
        "password": "123456"
    })
    assert response.status_code == 400 # debería retornar un error 400



#: cada correo identifica a un solo usuario, entonces la tienda no debe dejar crear dos cuentas con el mismo.
def test_tc06_registro_correo_repetido(): 
    datos = {
        "email": "testuser@example.com",
        "password": "123456"
    }

    primera = requests.post(f"{BASE}/register", json=datos)
    assert primera.status_code == 201

    segunda = requests.post(f"{BASE}/register", json=datos)
    assert segunda.status_code == 409

