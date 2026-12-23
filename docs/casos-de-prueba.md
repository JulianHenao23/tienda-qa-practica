# Casos de prueba - Tienda QA

Cada caso sale de una regla del negocio (se ve en  `tienda/README.md`).
Estado: Pasó / Falló / Pendiente.

## Registro (Los estados corresponden a la ejecución contra la tienda con errores (`BUGS=on`).)

| ID | Caso | Datos | Esperado | Estado | Automatizado en |
|---|---|---|---|---|---|
| TC-01 | Registro con datos válidos | qa1@correo.com / clave123 | 201 | Pasó | tests/test_api_registro_usuario.py |
| TC-02 | Registro con clave vacía | testuser@example.com / (vacía) | 400 | Pasó | tests/test_api_registro_usuario.py |
| TC-03 | Registro con clave de 5 caracteres | testuser@example.com / 12345 | 400 | Pasó | tests/test_api_registro_usuario.py |
| TC-04 | Registro con clave de 6 caracteres | testuser@example.com / 123456 | 201 | Pasó | tests/test_api_registro_usuario.py |
| TC-05 | Registro con correo sin "@" | testuserexample.com / 123456 | 400 | Falló (BUG-01) | tests/test_api_registro_usuario.py |
| TC-06 | Registro con correo repetido | mismo correo dos veces | 409 | Pasó | tests/test_api_registro_usuario.py |


## Login 
| ID | Caso | Datos | Esperado | Estado | Automatizado en |
|---|---|---|---|---|---|
| TC-07 | Inicio de sesion con datos válidos | qa@correo.com / clave123 | 200 | Pasó | tests/test_api_inicio_sesion.py |
| TC-08 | Inicio de sesion con contraseña equivocada | qa@correo.com / contraquenoesvalida | 401 | Pasó | tests/test_api_inicio_sesion.py |
| TC-09 | inicio sesion con la clave en otras mayusculas | qa@correo.com / CLAVE123 | 401 | Fallo (BUG-02) | tests/test_api_inicio_sesion.py |
| TC-10 | inicio sesion con usuario inexistente | usuario@inexistente.com / contrainventada | 401 | Paso | tests/test_api_inicio_sesion.py |