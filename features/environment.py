"""Behave hooks: start Playwright before each scenario, close it after."""

import os

from playwright.sync_api import sync_playwright

from utils.extent_report import ExtentReport

_extent = ExtentReport(title="Cucumber BDD Automation Report")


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
    status = "pass" if scenario.status == "passed" else "fail"
    steps = [
        f"{step.keyword} {step.name} — {step.status}"
        for step in scenario.steps
    ]
    _extent.add_test(
        name=f"{scenario.feature.name}: {scenario.name}",
        status=status,
        duration=scenario.duration,
        steps=steps,
    )


def after_all(context):
    path = _extent.generate("reports/extent-bdd-report.html")
    print(f"\nExtent BDD report generated: {path}")
