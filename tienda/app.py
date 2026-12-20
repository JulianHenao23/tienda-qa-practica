"""Tienda de práctica para QA Automation.

BUGS=on  -> versión con errores intencionales (por defecto)
BUGS=off -> versión correcta (sirve de referencia: tus pruebas deben pasar aquí)
"""
import copy
import os
import random
import time
import uuid

from flask import Flask, jsonify, render_template_string, request

app = Flask(__name__)
BUGS = os.getenv("BUGS", "on").lower() == "on"

INITIAL_PRODUCTS = [
    {"id": 1, "name": "Camiseta", "category": "ropa", "price": 25.0, "stock": 10},
    {"id": 2, "name": "Gorra", "category": "ropa", "price": 15.0, "stock": 5},
    {"id": 3, "name": "Taza", "category": "hogar", "price": 9.5, "stock": 20},
    {"id": 4, "name": "Libreta", "category": "papeleria", "price": 4.0, "stock": 0},
    {"id": 5, "name": "Mochila", "category": "ropa", "price": 60.0, "stock": 3},
]
PRODUCTS = copy.deepcopy(INITIAL_PRODUCTS)
USERS, TOKENS, CARTS, ORDERS = {}, {}, {}, []


def err(msg, code):
    return jsonify({"error": msg}), code


def current_user():
    token = request.headers.get("Authorization", "").replace("Bearer ", "")
    return TOKENS.get(token)


def cart_view(email):
    items, total = [], 0.0
    for pid, qty in CARTS.get(email, {}).items():
        p = next(x for x in PRODUCTS if x["id"] == pid)
        sub = p["price"] * qty
        items.append({"product_id": pid, "name": p["name"], "qty": qty, "subtotal": sub})
        total += sub
    # Regla: compras de MÁS de 100 reciben 10% de descuento
    discount = total >= 100 if BUGS else total > 100
    if discount:
        total = round(total * 0.9, 2)
    return {"items": items, "total": total, "discount_applied": discount}


# ---------- API ----------
@app.post("/api/reset")
def reset():
    """Ayuda para pruebas: deja todo como al inicio."""
    global PRODUCTS
    PRODUCTS = copy.deepcopy(INITIAL_PRODUCTS)
    USERS.clear(); TOKENS.clear(); CARTS.clear(); ORDERS.clear()
    return jsonify({"message": "ok"})


@app.post("/api/register")
def register():
    d = request.get_json(silent=True) or {}
    email, pw = d.get("email", ""), d.get("password", "")
    if not BUGS and "@" not in email:          # BUG 1
        return err("Correo inválido", 400)
    if len(pw) < 6:
        return err("La contraseña debe tener mínimo 6 caracteres", 400)
    if email in USERS:
        return err("El correo ya existe", 409)
    USERS[email] = pw
    return jsonify({"message": "Usuario creado"}), 201


@app.post("/api/login")
def login():
    d = request.get_json(silent=True) or {}
    email, pw = d.get("email", ""), d.get("password", "")
    stored = USERS.get(email)
    if stored is None:
        return err("Credenciales incorrectas", 401)
    ok = stored.lower() == pw.lower() if BUGS else stored == pw   # BUG 2
    if not ok:
        return err("Credenciales incorrectas", 401)
    token = uuid.uuid4().hex
    TOKENS[token] = email
    return jsonify({"token": token})


@app.get("/api/products")
def products():
    q, cat = request.args.get("q", ""), request.args.get("category", "")
    res = PRODUCTS
    if q:                                       # BUG 3
        res = [p for p in res if (q in p["name"] if BUGS else q.lower() in p["name"].lower())]
    if cat:
        res = [p for p in res if p["category"] == cat]
    return jsonify(res)


@app.get("/api/products/<int:pid>")
def product(pid):
    p = next((x for x in PRODUCTS if x["id"] == pid), None)
    if p is None:                               # BUG 4
        return (jsonify({}), 200) if BUGS else err("Producto no encontrado", 404)
    return jsonify(p)


@app.get("/api/cart")
def get_cart():
    email = current_user()
    if not email:
        return err("No autorizado", 401)
    return jsonify(cart_view(email))


@app.post("/api/cart")
def add_cart():
    email = current_user()
    if not email:
        return err("No autorizado", 401)
    d = request.get_json(silent=True) or {}
    pid, qty = d.get("product_id"), d.get("qty", 1)
    p = next((x for x in PRODUCTS if x["id"] == pid), None)
    if p is None:
        return err("Producto no existe", 404)
    if not isinstance(qty, int):
        return err("Cantidad inválida", 400)
    if not BUGS and qty <= 0:                   # BUG 5
        return err("La cantidad debe ser mayor a 0", 400)
    cart = CARTS.setdefault(email, {})
    if not BUGS and cart.get(pid, 0) + qty > p["stock"]:   # BUG 6
        return err("Sin stock suficiente", 400)
    cart[pid] = cart.get(pid, 0) + qty
    return jsonify(cart_view(email))


@app.delete("/api/cart/<int:pid>")
def del_cart(pid):
    email = current_user()
    if not email:
        return err("No autorizado", 401)
    cart = CARTS.setdefault(email, {})
    if BUGS and cart.get(pid, 0) > 1:           # BUG 7
        cart[pid] -= 1
    else:
        cart.pop(pid, None)
    return jsonify(cart_view(email))


@app.post("/api/checkout")
def checkout():
    email = current_user()
    if not email:
        return err("No autorizado", 401)
    cart = CARTS.get(email, {})
    if not cart:
        return err("El carrito está vacío", 400)
    d = request.get_json(silent=True) or {}
    address, card = str(d.get("address", "")).strip(), str(d.get("card", ""))
    if not BUGS and not address:                # BUG 8
        return err("La dirección es obligatoria", 400)
    if not (card.isdigit() and len(card) == 16):
        return err("Tarjeta inválida (16 dígitos)", 400)
    if BUGS and random.random() < 0.2:          # BUG 9 (intermitente)
        time.sleep(3)
    view = cart_view(email)
    for pid, qty in cart.items():
        next(x for x in PRODUCTS if x["id"] == pid)["stock"] -= qty
    ORDERS.append({"user": email, "total": view["total"]})
    CARTS[email] = {}
    return jsonify({"order_id": len(ORDERS), "total": view["total"]}), 201


# ---------- Página ----------
PAGE = """<!doctype html><html lang="es"><head><meta charset="utf-8">
<title>Tienda QA</title>
<style>
body{font-family:sans-serif;max-width:820px;margin:20px auto;padding:0 12px}
section{border:1px solid #ccc;border-radius:8px;padding:12px;margin-bottom:14px}
input,button,select{padding:6px;margin:3px}
.prod{display:flex;justify-content:space-between;border-bottom:1px solid #eee;padding:6px 0}
#msg{font-weight:bold}
</style></head><body>
<h1>Tienda QA</h1><p id="msg" data-testid="msg"></p>

<section><h3>Cuenta</h3>
<input id="email" data-testid="email" placeholder="correo">
<input id="password" data-testid="password" type="password" placeholder="contraseña">
<button data-testid="btn-register" onclick="register()">Registrarse</button>
<button data-testid="btn-login" onclick="login()">Entrar</button>
<span id="who" data-testid="who"></span></section>

<section><h3>Productos</h3>
<input id="q" data-testid="search" placeholder="buscar">
<select id="cat" data-testid="category"><option value="">todas</option>
<option>ropa</option><option>hogar</option><option>papeleria</option></select>
<button data-testid="btn-search" onclick="loadProducts()">Buscar</button>
<div id="products" data-testid="products"></div></section>

<section><h3>Carrito</h3><div id="cart" data-testid="cart"></div>
<p>Total: $<span id="total" data-testid="total">0</span></p>
<input id="address" data-testid="address" placeholder="dirección">
<input id="card" data-testid="card" placeholder="tarjeta (16 dígitos)">
<button data-testid="btn-checkout" onclick="checkout()">Pagar</button></section>

<script>
let token = null;
const $ = s => document.querySelector(s);
const msg = t => $('#msg').textContent = t;
async function api(path, method='GET', body){
  const r = await fetch('/api/'+path,{method,
    headers:{'Content-Type':'application/json',...(token?{Authorization:'Bearer '+token}:{})},
    body: body?JSON.stringify(body):undefined});
  return {status:r.status, data:await r.json()};
}
async function register(){
  const r = await api('register','POST',{email:$('#email').value,password:$('#password').value});
  msg(r.data.message || r.data.error);
}
async function login(){
  const r = await api('login','POST',{email:$('#email').value,password:$('#password').value});
  if(r.data.token){token=r.data.token; $('#who').textContent='Sesión: '+$('#email').value; msg('Sesión iniciada'); loadCart();}
  else msg(r.data.error);
}
async function loadProducts(){
  const r = await api('products?q='+encodeURIComponent($('#q').value)+'&category='+$('#cat').value);
  $('#products').innerHTML = r.data.map(p =>
   `<div class="prod" data-testid="product-${p.id}"><span>${p.name} - $${p.price} (stock ${p.stock})</span>
    <button data-testid="add-${p.id}" onclick="addToCart(${p.id})">Agregar</button></div>`).join('');
}
async function addToCart(id){
  const r = await api('cart','POST',{product_id:id,qty:1});
  if(r.data.error) msg(r.data.error); else {msg('Agregado'); renderCart(r.data);}
}
async function removeFromCart(id){ renderCart((await api('cart/'+id,'DELETE')).data); }
async function loadCart(){ const r = await api('cart'); if(!r.data.error) renderCart(r.data); }
function renderCart(c){
  $('#cart').innerHTML = c.items.map(i =>
   `<div data-testid="cart-item-${i.product_id}">${i.name} x${i.qty} = $${i.subtotal}
    <button data-testid="remove-${i.product_id}" onclick="removeFromCart(${i.product_id})">Quitar</button></div>`).join('');
  $('#total').textContent = c.total;
}
async function checkout(){
  const r = await api('checkout','POST',{address:$('#address').value,card:$('#card').value});
  if(r.data.error) msg(r.data.error); else {msg('Pedido #'+r.data.order_id+' confirmado'); loadCart(); loadProducts();}
}
loadProducts();
</script></body></html>"""


@app.get("/")
def index():
    return render_template_string(PAGE)


if __name__ == "__main__":
    print(f"Modo BUGS: {'ON' if BUGS else 'OFF'}")
    app.run(port=5000, debug=False)
