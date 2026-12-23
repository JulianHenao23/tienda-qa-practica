import requests
BASE = "http://127.0.0.1:5000/api"

def login(correo, clave):
    return requests.post(f"{BASE}/login",
                         json={"email": correo, "password": clave})


def test_tc07_inicio_sesion_datos_validos(usuario_registrado):
    response = login("qa@correo.com", "clave123")
    assert response.status_code == 200 
    assert "token" in response.json() 


def test_tc08_inicio_sesion_contraseña_invalida(usuario_registrado):
    response = login("qa@correo.com", "contrainvalida")
    assert response.status_code == 401

#debe distinguir entre mayúsculas y minúsculas en la contraseña y arrojar 401 de que
# no es la misma contraseña 
def test_tc09_inicio_sesion_contraseña_mayusculas(usuario_registrado):  
    response = login("qa@correo.com", "CLAVE123")
    assert response.status_code == 401 


def test_tc10_inicio_sesion_usuario_inexistente():
    response = login("usuario@inexistente.com", "contrainventada")
    assert response.status_code == 401
