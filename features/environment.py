"""Behave hooks: start Playwright before each scenario, close it after."""

import os

from playwright.sync_api import sync_playwright


def before_scenario(context, scenario):
    context.playwright = sync_playwright().start()
    headless = os.getenv("HEADLESS", "true").lower() != "false"
    context.browser = context.playwright.chromium.launch(headless=headless)
    context.browser_context = context.browser.new_context(
        viewport={"width": 1280, "height": 720}
    )
    context.page = context.browser_context.new_page()


def after_scenario(context, scenario):
    if scenario.status == "failed":
        os.makedirs("reports", exist_ok=True)
        context.page.screenshot(
            path=f"reports/{scenario.name.replace(' ', '_')}.png", full_page=True
        )
    context.browser_context.close()
    context.browser.close()
    context.playwright.stop()
