import pytest
from playwright.sync_api import Page

from pages.login_page import LoginPage
from utils.config import Config


@pytest.mark.smoke
def test_valid_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(Config.USERNAME, Config.PASSWORD)
    login_page.assert_login_successful()


@pytest.mark.regression
def test_invalid_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("invalid_user", "wrong_password")
    login_page.assert_login_failed()
