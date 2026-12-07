import re
import time

import pytest
from playwright.sync_api import Page, Route, expect

BASE_URL = "https://automationexercise.com"
AD_DOMAINS = ("googlesyndication", "doubleclick", "googleadservices", "adservice")


@pytest.fixture(autouse=True)
def block_ads(page: Page) -> None:
    page.set_default_timeout(45000)

    def handle_route(route: Route) -> None:
        if any(domain in route.request.url for domain in AD_DOMAINS):
            route.abort()
        else:
            route.continue_()

    page.route("**/*", handle_route)


def unique_email() -> str:
    return f"student{int(time.time() * 1000)}@example.com"


def register_account(page: Page, email: str, password: str) -> None:
    page.goto(f"{BASE_URL}/login")
    page.locator('input[data-qa="signup-name"]').fill("Student QA")
    page.locator('input[data-qa="signup-email"]').fill(email)
    page.locator('button[data-qa="signup-button"]').click()
    page.locator('input[data-qa="password"]').fill(password)
    page.locator('input[data-qa="first_name"]').fill("Student")
    page.locator('input[data-qa="last_name"]').fill("QA")
    page.locator('input[data-qa="address"]').fill("Test street 1")
    page.locator('select[data-qa="country"]').select_option("India")
    page.locator('input[data-qa="state"]').fill("Test state")
    page.locator('input[data-qa="city"]').fill("Test city")
    page.locator('input[data-qa="zipcode"]').fill("123456")
    page.locator('input[data-qa="mobile_number"]').fill("9000000000")
    page.locator('button[data-qa="create-account"]').click()
    for _ in range(2):
        if page.get_by_text("under heavy load").is_visible():
            page.wait_for_timeout(3000)
            page.reload()
        else:
            break
    expect(page.get_by_text("Account Created!")).to_be_visible()


def delete_account(page: Page) -> None:
    page.goto(f"{BASE_URL}/delete_account")
    for _ in range(2):
        if page.get_by_text("under heavy load").is_visible():
            page.wait_for_timeout(3000)
            page.reload()
        else:
            break
    expect(page.get_by_text("Account Deleted!")).to_be_visible()


def test_user_registration(page: Page) -> None:
    email = unique_email()
    register_account(page, email, "password123")
    page.locator('a[data-qa="continue-button"]').click()
    expect(page.get_by_text("Logged in as")).to_be_visible()
    delete_account(page)


def test_product_search(page: Page) -> None:
    page.goto(f"{BASE_URL}/products")
    page.locator("#search_product").fill("Blue Top")
    page.locator("#submit_search").click()
    expect(page.get_by_text("Searched Products")).to_be_visible()
    expect(page.locator(".features_items").get_by_text("Blue Top").first).to_be_visible()


def test_add_product_to_cart(page: Page) -> None:
    page.goto(f"{BASE_URL}/product_details/1")
    page.get_by_role("button", name="Add to cart").click()
    expect(page.get_by_text("Your product has been added to cart.")).to_be_visible()
    page.get_by_role("link", name="View Cart").click()
    expect(page.locator("#cart_info")).to_contain_text("Blue Top")


def test_checkout_place_order(page: Page) -> None:
    email = unique_email()
    register_account(page, email, "password123")
    page.locator('a[data-qa="continue-button"]').click()
    page.goto(f"{BASE_URL}/product_details/1")
    page.get_by_role("button", name="Add to cart").click()
    page.get_by_role("link", name="View Cart").click()
    page.get_by_text("Proceed To Checkout").click()
    page.locator('a[href="/payment"]').click()
    page.locator('input[data-qa="name-on-card"]').fill("Student QA")
    page.locator('input[data-qa="card-number"]').fill("4111111111111111")
    page.locator('input[data-qa="cvc"]').fill("123")
    page.locator('input[data-qa="expiry-month"]').fill("12")
    page.locator('input[data-qa="expiry-year"]').fill("2030")
    page.locator('button[data-qa="pay-button"]').click()
    expect(page.get_by_text("Order Placed!")).to_be_visible()
    delete_account(page)


def test_user_logout(page: Page) -> None:
    email = unique_email()
    register_account(page, email, "password123")
    page.locator('a[data-qa="continue-button"]').click()
    page.goto(f"{BASE_URL}/logout")
    expect(page).to_have_url(re.compile(r"/login$"))
    expect(page.get_by_text("Login to your account")).to_be_visible()
    page.locator('input[data-qa="login-email"]').fill(email)
    page.locator('input[data-qa="login-password"]').fill("password123")
    page.locator('button[data-qa="login-button"]').click()
    delete_account(page)
