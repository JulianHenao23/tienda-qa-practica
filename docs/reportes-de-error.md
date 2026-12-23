### BUG-01: Acepta correos sin arroba en /api/register

- **Caso relacionado:** TC-05
- **Severidad:** Media
- **Prioridad:** Media
- **Entorno:** Tienda QA, BUGS=on, Windows, API con requests

**Pasos para reproducir**
1. Enviar una petición `POST http://127.0.0.1:5000/api/register`.
2. Usar estos datos en el cuerpo de la peticion: 
```json
{"email": "testuserexample.com", "password": "123456"}
```

**Resultado esperado**
Código 400 con el mensaje "Correo inválido" y sin poder crear el usuario.

**Resultado actual**
Código 201 con el mensaje "Usuario creado". El usuario queda registrado con un correo que no es válido.

**Evidencia**
```
FAILED tests/test_registrar_usuario.py::test_tc05_registro_correo_sin_arroba - assert 201 == 400
======= 1 failed, 5 passed, 1 warning in 0.71s ========
```

**Verificación**
Con BUGS=off el caso TC-05 pasa (la tienda responde 400), por lo que el fallo se origina en la tienda y no en la prueba.
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------

### BUG-02: El login acepta la contraseña escrita en mayuscula en /api/login 

- **Caso relacionado:** TC-09
- **Severidad:** Media
- **Prioridad:** Media
- **Entorno:** Tienda QA, BUGS=on, Windows, API con requests

**Pasos para reproducir**

1. Registrar un usuario con `POST http://127.0.0.1:5000/api/register`:
```json
{"email": "qa@correo.com", "password": "clave123"}
```
2. Enviar `POST http://127.0.0.1:5000/api/login` con la misma clave en mayúsculas:
```json
{"email": "qa@correo.com", "password": "CLAVE123"}
```

**Resultado esperado**
Código 401 con el mensaje "Credenciales Incorrectas" y sin poder iniciar con ese correo y contraseña 

**Resultado actual**
Código 200 ,  El login se acepta y se devuelve un token 

**Evidencia**
```
FAILED tests/test_api_inicio_sesion.py::test_tc09_inicio_sesion_contraseña_mayusculas - assert 200 == 401
```

**Verificación**
Con BUGS=off el caso TC-09 pasa (la api responde 401 y se cumple la regla), por lo que el fallo se origina en la tienda y no en la prueba.
