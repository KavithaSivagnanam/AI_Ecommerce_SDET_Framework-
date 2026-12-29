import json
from pathlib import Path

import pytest

from pages.login_page import LoginPage
from utils.logger import logger


data_path = Path(__file__).resolve().parents[2] / "test_data" / "login_data.json"

with open(data_path, "r") as file:
    login_data = json.load(file)


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        (
            login_data["invalid_user"]["username"],
            login_data["invalid_user"]["password"],
            "Username and password do not match any user in this service"
        ),
        (
            login_data["empty_user"]["username"],
            login_data["empty_user"]["password"],
            "Username is required"
        )
    ]
)
def test_invalid_login(page, username, password, expected_error):

    logger.info("Starting negative login test")

    login_page = LoginPage(page)

    login_page.open()

    login_page.enter_username(username)

    login_page.enter_password(password)

    login_page.click_login()

    error_message = login_page.get_error_message()

    assert expected_error in error_message

    logger.info("Negative login test completed")