# Лабораторная работа №5 — CI/CD пайплайн

![Quality Gate](https://github.com/timkazy/quality-management-labs/actions/workflows/quality-gate.yml/badge.svg)
![Coverage](https://codecov.io/gh/timkazy/quality-management-labs/branch/main/graph/badge.svg)

Полный пайплайн контроля качества веб-приложения собран в `.github/workflows/quality-gate.yml`.

## Этапы пайплайна

- `lint` — проверка стиля кода первой лабораторной через ruff.
- `unit-tests` — юнит-тесты с покрытием и отправкой отчёта в Codecov.
- `e2e-tests` — E2E-тесты второй лабораторной в матрице браузеров Chromium, Firefox и WebKit.
- `lighthouse` — аудит производительности и доступности третьей лабораторной.
- `visual-tests` — визуальный скриншот-тест пятой лабораторной.
- `deploy-reports` — публикация отчётов на GitHub Pages.
- `summary` — сводная проверка quality gate: падение линтера, юнит-тестов, E2E или визуального теста блокирует сборку.
- `notify` — отправка отчёта на email при ночном запуске по расписанию.

## Защита ветки main

В настройках репозитория включите защиту ветки `main`:

- Require status checks to pass before merging.
- Require branches to be up to date before merging.
- В качестве обязательных проверок выберите `lint`, `unit-tests`, `e2e-tests`, `visual-tests`.

## Ночной запуск

Полный пайплайн запускается по расписанию каждый день в 6:00 UTC и отправляет результат на email. Для отправки писем нужны секреты `SMTP_SERVER`, `SMTP_USERNAME`, `SMTP_PASSWORD` и `REPORT_EMAIL`.

## Визуальное тестирование

Скриншот-тест находится в `tests_visual` и сравнивает тестовую страницу с эталонным изображением:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m pytest tests_visual
```

Эталон хранится в `tests_visual/baselines/home.png`.
