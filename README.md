# Управление качеством — лабораторные работы

Учебный проект по дисциплине «Управление качеством». Здесь собраны лабораторные работы по тестированию и CI/CD веб-приложений на Python.

![Quality Gate](https://github.com/timkazy/quality-management-labs/actions/workflows/quality-gate.yml/badge.svg)
![Coverage](https://codecov.io/gh/timkazy/quality-management-labs/branch/main/graph/badge.svg)

## Лабораторные работы

| № | Тема | Инструменты |
|---|------|-------------|
| 1 | Статический анализ кода и юнит-тестирование | ruff, pytest, coverage.py |
| 2 | E2E-тестирование веб-приложения | Playwright, pytest |
| 3 | Аудит производительности и доступности | Lighthouse CI, GitHub Actions |
| 4 | Нагрузочное тестирование | K6 |
| 5 | CI/CD-пайплайн и контроль качества | GitHub Actions, pytest, ruff, Codecov |

## Структура репозитория

Каждая лабораторная работа находится в отдельной папке и имеет собственные зависимости:

```
lab1_static_pytest/
lab2_playwright_python/
lab3_lighthouse/
lab4_k6/
lab5_github_actions/
```

## Запуск

Подробные инструкции по запуску и описанию каждой работы находятся в `README.md` внутри соответствующей папки (`lab1_static_pytest/README.md` — `lab5_github_actions/README.md`).

Пример для лабораторной работы №1:

```bash
cd lab1_static_pytest
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m pytest
```

Для лабораторной работы №4 нагрузочные сценарии запускаются через K6 в Docker — подробности в `lab4_k6/README.md`.

## CI/CD

Проверки запускаются автоматически через GitHub Actions при push и pull request:

- `Lab 1 — Tests` — линтер и юнит-тесты.
- `Lab 3 — Lighthouse CI` — аудит производительности и доступности.
- `Quality Gate` — полный пайплайн с юнит-тестами, E2E-тестами в трёх браузерах, Lighthouse, визуальным тестом и сводной проверкой.
