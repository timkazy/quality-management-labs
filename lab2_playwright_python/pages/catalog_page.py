from playwright.sync_api import Locator, Page


class CatalogPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.title: Locator = page.get_by_role("heading", name="Каталог")
        self.products: Locator = page.get_by_role("listitem")

    def goto(self) -> None:
        self.page.goto("/catalog")

    def add_first_to_cart(self) -> None:
        self.page.get_by_role("button", name="Добавить в корзину").first.click()
