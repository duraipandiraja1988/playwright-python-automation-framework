"""Step definitions for login.feature.

Steps talk to the Page Object (LoginPage) only — no locators live here.
That is the Page Object Model + Cucumber (Behave) pattern.
"""

from behave import given, then, when

from pages.login_page import LoginPage
from utils.config import Config


@given("I am on the login page")
def step_open_login_page(context):
    context.login_page = LoginPage(context.page)
    context.login_page.open()


@when("I enter valid username and password")
def step_enter_valid_credentials(context):
    context.login_page.username_input.fill(Config.USERNAME)
    context.login_page.password_input.fill(Config.PASSWORD)


@when('I enter username "{username}" and password "{password}"')
def step_enter_credentials(context, username, password):
    context.login_page.username_input.fill(username)
    context.login_page.password_input.fill(password)


@when("I click the login button")
def step_click_login(context):
    context.login_page.login_button.click()


@then("I should see the products page")
def step_assert_products_page(context):
    context.login_page.assert_login_successful()


@then("I should see an error message")
def step_assert_error_message(context):
    context.login_page.assert_login_failed()
