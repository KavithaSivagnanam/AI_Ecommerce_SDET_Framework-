
import os
from playwright.sync_api import sync_playwright


def test_homepage_title():

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=os.getenv("CI") == "true"
        )

        page = browser.new_page()

        page.goto("https://example.com")

        title = page.title()

        assert title == "Example Domain"

        browser.close()
