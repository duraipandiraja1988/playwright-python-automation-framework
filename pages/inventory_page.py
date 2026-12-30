from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Products page shown after a successful login."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.title = page.locator("[data-test='title']")
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")

    def _product_slug(self, product_name: str) -> str:
        return product_name.lower().replace(" ", "-")

    def add_product_to_cart(self, product_name: str) -> None:
        slug = self._product_slug(product_name)
        self.page.locator(f"[data-test='add-to-cart-{slug}']").click()

    def remove_product_from_cart(self, product_name: str) -> None:
        slug = self._product_slug(product_name)
        self.page.locator(f"[data-test='remove-{slug}']").click()

    def assert_cart_count(self, count: str) -> None:
        expect(self.cart_badge).to_have_text(count)

    def assert_cart_empty(self) -> None:
        expect(self.cart_badge).to_be_hidden()
