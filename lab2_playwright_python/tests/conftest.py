import socket
import subprocess
import sys
import time

import pytest
from playwright.sync_api import Page

BASE_URL = "http://127.0.0.1:8000"


def port_is_busy(port: int) -> bool:
    with socket.socket() as sock:
        return sock.connect_ex(("127.0.0.1", port)) == 0


@pytest.fixture(scope="session", autouse=True)
def demo_server():
    if port_is_busy(8000):
        pytest.fail("Порт 8000 занят: остановите другой сервер перед запуском тестов")
    process = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app.main:app", "--port", "8000"],
    )
    for _ in range(50):
        try:
            socket.create_connection(("127.0.0.1", 8000), timeout=0.2).close()
            break
        except OSError:
            time.sleep(0.2)
    yield
    process.terminate()
    process.wait()


@pytest.fixture(autouse=True)
def clear_cart(page: Page):
    page.request.post(f"{BASE_URL}/cart/clear")
    yield
