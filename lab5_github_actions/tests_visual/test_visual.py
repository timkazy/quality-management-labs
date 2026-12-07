from pathlib import Path

import pytest
from PIL import Image, ImageChops
from playwright.sync_api import Page

BASE_DIR = Path(__file__).parent
ACTUAL = BASE_DIR / "actual" / "home.png"
BASELINE = BASE_DIR / "baselines" / "home.png"

PAGE = """<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Контроль качества</title>
</head>
<body style="margin:0;background:#ffffff">
  <main style="max-width:640px;margin:40px auto;border:2px solid #1f4e79;border-radius:12px;overflow:hidden">
    <div style="height:96px;background:#1f4e79"></div>
    <div style="display:flex;gap:12px;padding:24px">
      <div style="width:80px;height:80px;background:#1f4e79"></div>
      <div style="width:80px;height:80px;background:#2e8b57"></div>
      <div style="width:80px;height:80px;background:#c0504d"></div>
    </div>
    <div style="height:24px;background:#2e8b57"></div>
  </main>
</body>
</html>"""


def test_home_page_matches_baseline(page: Page) -> None:
    page.set_viewport_size({"width": 800, "height": 600})
    page.set_content(PAGE)

    ACTUAL.parent.mkdir(parents=True, exist_ok=True)
    page.screenshot(path=str(ACTUAL))

    if not BASELINE.exists():
        BASELINE.parent.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=str(BASELINE))
        pytest.skip("Эталонный скриншот создан, запустите тест повторно")

    actual = Image.open(ACTUAL).convert("RGB")
    baseline = Image.open(BASELINE).convert("RGB")
    diff = ImageChops.difference(actual, baseline)
    changed_mask = diff.convert("L").point(lambda value: 255 if value > 10 else 0)
    changed = changed_mask.histogram()[255]
    total = diff.width * diff.height

    assert changed / total < 0.01, f"Отличия на {changed} пикселях из {total}"
