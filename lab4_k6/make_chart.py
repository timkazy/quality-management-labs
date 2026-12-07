import json
from pathlib import Path

import matplotlib.pyplot as plt

RESULTS = Path("results")
runs = [
    (5, "vus5.json"),
    (10, "vus10.json"),
    (20, "vus20.json"),
    (40, "vus40b.json"),
    (100, "vus100.json"),
]

vus = []
p95 = []
avg = []
for count, name in runs:
    data = json.loads((RESULTS / name).read_text(encoding="utf-8"))
    duration = data["metrics"]["http_req_duration"]
    vus.append(count)
    p95.append(duration["p(95)"])
    avg.append(duration["avg"])

plt.figure(figsize=(8, 5))
plt.plot(vus, p95, marker="o", label="p95, мс")
plt.plot(vus, avg, marker="s", label="среднее, мс")
plt.title("Зависимость задержки от числа виртуальных пользователей")
plt.xlabel("Виртуальные пользователи (VU)")
plt.ylabel("Задержка, мс")
plt.xticks(vus)
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(RESULTS / "latency_chart.png", dpi=150)
print("saved", RESULTS / "latency_chart.png")
for count, a, p in zip(vus, avg, p95):
    print(f"VUS={count}: avg={a:.0f}ms p95={p:.0f}ms")
