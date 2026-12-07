import re

from playwright.sync_api import Page, expect

from pages.login_page import LoginPage


def test_login_with_valid_credentials(page: Page) -> None:
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("user@example.com", "password123")
    expect(page).to_have_url(re.compile(r"/catalog$"))


def test_login_with_invalid_credentials(page: Page) -> None:
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("wrong@example.com", "wrongpass")
    expect(login_page.error_message).to_have_text("Неверный email или пароль")


def test_login_with_empty_fields(page: Page) -> None:
    login_page = LoginPage(page)
    login_page.goto()
    login_page.submit_button.click()
    expect(page).to_have_url(re.compile(r"/login$"))
