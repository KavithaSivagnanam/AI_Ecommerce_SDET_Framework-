import json
from pathlib import Path

from pages.login_page import LoginPage
from utils.logger import logger


# Read login test data
data_path = Path(__file__).resolve().parents[2] / "test_data" / "login_data.json"

with open(data_path, "r") as file:
    login_data = json.load(file)


def test_successful_login(page):

    logger.info("Starting successful login test")

    login_page = LoginPage(page)

    login_page.open()

    logger.info("Entering username and password")

    login_page.enter_username(
        login_data["valid_user"]["username"]
    )

    login_page.enter_password(
        login_data["valid_user"]["password"]
    )

    login_page.click_login()

    assert "inventory.html" in page.url

    assert page.locator(".title").inner_text() == "Products"

    logger.info("Login test completed successfully")