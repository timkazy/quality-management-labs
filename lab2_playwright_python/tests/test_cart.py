from playwright.sync_api import Page, expect

from pages.catalog_page import CatalogPage
from pages.cart_page import CartPage


def test_cart_shows_added_product(page: Page) -> None:
    catalog_page = CatalogPage(page)
    catalog_page.goto()
    catalog_page.add_first_to_cart()
    expect(page.get_by_text("Ноутбук")).to_be_visible()


def test_checkout_clears_cart(page: Page) -> None:
    catalog_page = CatalogPage(page)
    catalog_page.goto()
    catalog_page.add_first_to_cart()
    cart_page = CartPage(page)
    cart_page.checkout()
    expect(cart_page.empty_message).to_be_visible()
