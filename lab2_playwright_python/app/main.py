from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, RedirectResponse, Response

app = FastAPI()

PRODUCTS = [
    {"id": 1, "name": "Ноутбук", "price": 50000},
    {"id": 2, "name": "Мышь", "price": 1500},
    {"id": 3, "name": "Клавиатура", "price": 3000},
]

cart: list[dict] = []

LOGIN_FORM = """
<h1>Вход</h1>
<form method="post" action="/login">
  <p>
    <label for="email">Email</label>
    <input id="email" name="email" type="email" required>
  </p>
  <p>
    <label for="password">Password</label>
    <input id="password" name="password" type="password" required>
  </p>
  <button type="submit">Войти</button>
</form>
"""

LOGIN_ERROR = """
<p role="alert">Неверный email или пароль</p>
"""


def page(title: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
</head>
<body>
  <nav>
    <a href="/">Главная</a> |
    <a href="/login">Вход</a> |
    <a href="/catalog">Каталог</a> |
    <a href="/cart">Корзина</a>
  </nav>
  <main>
{body}
  </main>
</body>
</html>"""


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    body = "<h1>Демо-магазин</h1><p>Учебный стенд для автотестов.</p>"
    return page("Главная", body)


@app.get("/login", response_class=HTMLResponse)
def login_form() -> str:
    return page("Вход", LOGIN_FORM)


@app.post("/login", response_class=HTMLResponse)
def login(email: str = Form(""), password: str = Form("")) -> HTMLResponse:
    if email == "user@example.com" and password == "password123":
        return RedirectResponse("/catalog", status_code=303)
    return HTMLResponse(page("Вход", LOGIN_ERROR + LOGIN_FORM), status_code=400)


@app.get("/catalog", response_class=HTMLResponse)
def catalog() -> str:
    items = []
    for product in PRODUCTS:
        items.append(
            f"""
            <li>
              <span>{product['name']} — {product['price']} руб.</span>
              <form method="post" action="/cart/add/{product['id']}">
                <button type="submit">Добавить в корзину</button>
              </form>
            </li>
            """
        )
    body = "<h1>Каталог</h1><ul>" + "".join(items) + "</ul>"
    return page("Каталог", body)


@app.post("/cart/add/{product_id}")
def add_to_cart(product_id: int) -> RedirectResponse:
    for product in PRODUCTS:
        if product["id"] == product_id:
            cart.append(product)
    return RedirectResponse("/cart", status_code=303)


@app.get("/cart", response_class=HTMLResponse)
def cart_page() -> str:
    if not cart:
        return page("Корзина", "<h1>Корзина</h1><p>Корзина пуста</p>")
    rows = []
    total = 0
    for product in cart:
        rows.append(f"<li>{product['name']} — {product['price']} руб.</li>")
        total += product["price"]
    body = (
        "<h1>Корзина</h1><ul>"
        + "".join(rows)
        + f"</ul><p>Итого: {total} руб.</p>"
        + '<form method="post" action="/cart/checkout">'
        + '<button type="submit">Оформить заказ</button></form>'
    )
    return page("Корзина", body)


@app.post("/cart/checkout")
def checkout() -> RedirectResponse:
    cart.clear()
    return RedirectResponse("/cart", status_code=303)


@app.post("/cart/clear")
def clear_cart() -> Response:
    cart.clear()
    return Response(status_code=204)
