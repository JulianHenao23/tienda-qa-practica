# Tienda QA (Para Practicar pruebas automatizadas)

Tienda pequeña hecha para practicar QA Automation: pantalla web + API.

# Cómo se corre 

```bash
pip install flask
python app.py                 # versión CON errores (BUGS=on)
BUGS=off python app.py        # versión correcta (en Windows: set BUGS=off)
```

Abre http://localhost:5000

# API

| Método | Ruta | Qué hace |
| POST -  /api/register | Crea usuario (email, password) 
| POST -  /api/login | Devuelve un token 
| GET -  /api/products?q=&category= | Lista y filtra los productos 
| GET -  /api/products/{id} | Detalle de un producto 
| GET -  /api/cart | Ver carrito (requiere token) 
| POST -  /api/cart | Agregar producto (product_id, qty) 
| DELETE -  /api/cart/{id} | Quitar producto 
| POST -  /api/checkout | Pagar (address, card de 16 dígitos) 
| POST -  /api/reset | Deja todo como al inicio (para pruebas) 

Token: enviar en el encabezado `Authorization: Bearer <token>`.

# Reglas del negocio 

- El correo debe ser válido y la contraseña tener mínimo 6 caracteres.
- La contraseña distingue mayúsculas y minúsculas.
- La búsqueda no distingue mayúsculas y minúsculas.
- La cantidad en el carrito debe ser mayor a 0 y no superar el stock.
- Compras de mas de 100.000 reciben 10% de descuento.
- Para pagar: dirección obligatoria y tarjeta de 16 dígitos.
- Un producto que no existe? debe responder 404.

## Plan de trabajo sugerido

1. Escribir casos de prueba manuales a partir de las reglas de arriba.
2. Ejecutarlos contra `BUGS=on` y anotar los fallos como reportes de error.
3. Automatizar la API (Postman o Python + requests/pytest).
4. Automatizar la pantalla (Playwright, Cypress o Selenium) usando los `data-testid`.
5. Correr todo en GitHub Actions.
6. Verificar que las pruebas pasan con `BUGS=off`.
