import pytest

from utils.extent_report import ExtentReport

_extent = ExtentReport(title="Playwright Python Automation Report")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1280, "height": 720}}


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        status = "pass" if report.passed else "fail" if report.failed else "skip"
        _extent.add_test(
            name=item.nodeid,
            status=status,
            duration=report.duration,
            error=str(report.longrepr) if report.failed else "",
        )


def pytest_sessionfinish(session, exitstatus):
    path = _extent.generate("reports/extent-report.html")
    print(f"\nExtent report generated: {path}")
