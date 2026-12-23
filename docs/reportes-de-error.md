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

### BUG-02:
