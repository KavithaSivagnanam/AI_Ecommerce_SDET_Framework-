
import pytest
import os
from playwright.sync_api import sync_playwright


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield

    report = outcome.get_result()

    setattr(item, "rep_" + report.when, report)


@pytest.fixture
def page(request):

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=os.getenv("CI") == "true",
            slow_mo=1000
        )

        browser_page = browser.new_page()

        yield browser_page

        # Take screenshot if test fails
        if request.node.rep_call.failed:

            os.makedirs("screenshots", exist_ok=True)

            browser_page.screenshot(
                path=f"screenshots/{request.node.name}.png"
            )

        browser.close()