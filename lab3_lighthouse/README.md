# Лабораторная работа №3 — аудит производительности и доступности (Lighthouse CI)

Демо-приложение на FastAPI (`app/main.py`) с маршрутами `/before` и `/` для сравнения производительности, а также конфигурация Lighthouse CI (`lighthouserc.json`).

## Запуск

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
npm install

# 1. Запустите приложение
uvicorn app.main:app --port 3000

# 2. В другом терминале запустите аудит
npx lhci autorun
```
