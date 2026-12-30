"""Step definitions for cart.feature, using LoginPage + InventoryPage."""

from behave import given, then, when

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import Config


@given("I am logged in with valid credentials")
def step_logged_in(context):
    login_page = LoginPage(context.page)
    login_page.open()
    login_page.login(Config.USERNAME, Config.PASSWORD)
    login_page.assert_login_successful()
    context.inventory_page = InventoryPage(context.page)


@given('I have added "{product}" to the cart')
def step_product_already_in_cart(context, product):
    context.inventory_page.add_product_to_cart(product)


@when('I add "{product}" to the cart')
def step_add_product(context, product):
    context.inventory_page.add_product_to_cart(product)


@when('I remove "{product}" from the cart')
def step_remove_product(context, product):
    context.inventory_page.remove_product_from_cart(product)


@then('the cart badge should show "{count}"')
def step_assert_cart_count(context, count):
    context.inventory_page.assert_cart_count(count)


@then("the cart badge should not be visible")
def step_assert_cart_empty(context):
    context.inventory_page.assert_cart_empty()
