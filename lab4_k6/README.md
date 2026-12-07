# Лабораторная работа №4 — нагрузочное тестирование

Нагрузочные сценарии для публичного API `jsonplaceholder.typicode.com` на K6.

## K6 через Docker

```bash
docker run --rm -i -v "%cd%:/scripts" -w /scripts grafana/k6 run load-test.js
```

Число виртуальных пользователей задаётся переменной `VUS`:

```bash
docker run --rm -i -v "%cd%:/scripts" -w /scripts grafana/k6 run -e VUS=5 load-test.js
```

## Сценарии

- Обычный нагрузочный тест: `-e VUS=5`, `-e VUS=10`, `-e VUS=20`, `-e VUS=40`, `-e VUS=100`.
- Stress-test: постепенный рост 100 → 500 → 1000 → 1500 VU до появления ошибок.
- Soak-test: `docker run --rm -i -v "%cd%:/scripts" -w /scripts -e HOST=http://host.docker.internal:8000 grafana/k6 run soak-test.js`.

## График

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python make_chart.py
```

График сохраняется в `results/latency_chart.png`.
