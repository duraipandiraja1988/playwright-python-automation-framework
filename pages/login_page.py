from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from utils.config import Config


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = page.get_by_placeholder("Username")
        self.password_input = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_message = page.locator("[data-test='error']")
        self.inventory_title = page.locator("[data-test='title']")

    def open(self) -> None:
        self.navigate(Config.BASE_URL)

    def login(self, username: str, password: str) -> None:
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def assert_login_successful(self) -> None:
        expect(self.inventory_title).to_have_text("Products")

    def assert_login_failed(self) -> None:
        expect(self.error_message).to_be_visible()
