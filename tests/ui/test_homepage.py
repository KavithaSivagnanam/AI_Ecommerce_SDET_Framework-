
from playwright.sync_api import sync_playwright


def test_homepage_title():

    with sync_playwright() as p:

        # Launch Chromium browser
        browser = p.chromium.launch(headless=False)

        # Create a new browser page
        page = browser.new_page()

        # Navigate to the website
        page.goto("https://example.com")

        # Get the page title
        title = page.title()

        # Verify the page title
        assert title == "Example Domain"

        # Close the browser
        browser.close()
