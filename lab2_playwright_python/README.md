# Лабораторная работа №2 — E2E-тестирование на Playwright

Локальный демо-магазин на FastAPI (`app/main.py`), Page Object модели (`pages/`) и E2E-тесты на `pytest-playwright` (`tests/`), а также тесты для публичного сайта (`tests_external/`).

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
playwright install

# Локальные тесты (сервер поднимается автоматически в conftest.py)
pytest

# Тесты для внешнего сайта
pytest tests_external
```
