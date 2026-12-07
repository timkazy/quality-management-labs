# Лабораторная работа №1 — статический анализ и юнит-тестирование

Модуль корзины покупок (`src/cart.py`) с юнит-тестами (`tests/test_cart.py`), проверкой стиля через `ruff` и измерением покрытия через `pytest-cov`.

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

ruff check .
ruff format --check .
pytest --cov=src --cov-branch --cov-report=term-missing --cov-fail-under=80
```
