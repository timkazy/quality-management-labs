import re

from playwright.sync_api import Page, expect

from pages.catalog_page import CatalogPage


def test_catalog_shows_products(page: Page) -> None:
    catalog_page = CatalogPage(page)
    catalog_page.goto()
    expect(catalog_page.title).to_be_visible()
    expect(page.get_by_text("Ноутбук")).to_be_visible()


def test_add_product_to_cart(page: Page) -> None:
    catalog_page = CatalogPage(page)
    catalog_page.goto()
    catalog_page.add_first_to_cart()
    expect(page).to_have_url(re.compile(r"/cart$"))
