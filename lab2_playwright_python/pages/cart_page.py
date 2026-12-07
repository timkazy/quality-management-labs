from playwright.sync_api import Locator, Page


class CartPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.empty_message: Locator = page.get_by_text("Корзина пуста")
        self.checkout_button: Locator = page.get_by_role(
            "button", name="Оформить заказ"
        )

    def goto(self) -> None:
        self.page.goto("/cart")

    def checkout(self) -> None:
        self.checkout_button.click()
