import time

from fastapi import FastAPI, Response
from fastapi.responses import HTMLResponse

app = FastAPI()

STYLE = """
body { font-family: Arial, sans-serif; margin: 0; background: #ffffff; color: #1a1a1a; }
header { background: #0b3d91; color: #ffffff; padding: 16px 24px; }
nav a { color: #ffffff; margin-right: 16px; }
main { max-width: 720px; margin: 0 auto; padding: 24px; }
.product { border: 1px solid #bbbbbb; border-radius: 8px; padding: 16px; margin-bottom: 16px; }
.price { font-weight: bold; }
footer { padding: 16px 24px; color: #444444; }
"""


def page(title: str, description: str, body: str, extra_head: str = "") -> str:
    return f"""<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{description}">
  <title>{title}</title>
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg'%3E%3C/svg%3E">
  <style>{STYLE}</style>
  {extra_head}
</head>
<body>
  <header>
    <nav aria-label="Основная навигация">
      <a href="/">Главная</a>
      <a href="/catalog">Каталог</a>
      <a href="/before">Версия до оптимизации</a>
    </nav>
  </header>
  <main>
{body}
  </main>
  <footer>Учебный демо-стенд для аудита Lighthouse</footer>
</body>
</html>"""


@app.get("/favicon.ico")
def favicon() -> Response:
    return Response(status_code=204)


@app.get("/robots.txt")
def robots() -> Response:
    return Response(content="User-agent: *\nAllow: /\n", media_type="text/plain")


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    body = """
    <h1>Учебный магазин техники</h1>
    <p>Небольшой демонстрационный сайт для проверки производительности и доступности.</p>
    <p><a href="/catalog">Перейти в каталог</a></p>
    """
    return page(
        "Учебный магазин техники",
        "Демонстрационный сайт для аудита производительности и доступности.",
        body,
    )


@app.get("/catalog", response_class=HTMLResponse)
def catalog() -> str:
    products = [
        ("Ноутбук", "50000"),
        ("Мышь", "1500"),
        ("Клавиатура", "3000"),
    ]
    items = []
    for name, price in products:
        items.append(
            f"""
            <li class="product">
              <h2>{name}</h2>
              <p class="price">{price} руб.</p>
            </li>
            """
        )
    body = "<h1>Каталог</h1><ul>" + "".join(items) + "</ul>"
    return page(
        "Каталог товаров",
        "Список товаров учебного магазина с ценами.",
        body,
    )


@app.get("/before", response_class=HTMLResponse)
def before() -> str:
    time.sleep(1.5)
    return """<!DOCTYPE html>
<html>
<head>
  <title>Страница до оптимизации</title>
  <style>
    body { font-family: Arial, sans-serif; }
    .hint { color: #aaaaaa; }
  </style>
</head>
<body>
  <h1>Каталог до оптимизации</h1>
  <h3>Ноутбук</h3>
  <p class="hint">Медленный ответ сервера, нет описания страницы и слабый контраст текста.</p>
</body>
</html>"""
