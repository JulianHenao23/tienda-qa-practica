import requests
BASE = "http://127.0.0.1:5000/api"

def login(correo, clave):
    return requests.post(f"{BASE}/login",
                         json={"email": correo, "password": clave})


def test_tc07_inicio_sesion_datos_validos(usuario_registrado):
    response = login("qa@correo.com", "contra123")
    assert response.status_code == 200 
    assert "token" in response.json() 


def test_tc08_inicio_sesion_contraseña_invalida(usuario_registrado):
    response = login("qa@correo.com", "contraquenoesvalida")
    assert response.status_code == 401

    
