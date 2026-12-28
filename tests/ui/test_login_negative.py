
import pytest
from pages.login_page import LoginPage


@pytest.mark.parametrize(
    "username, password, expected_error",
    [
        (
            "wrong_user",
            "secret_sauce",
            "Username and password do not match any user in this service"
        ),
        (
            "standard_user",
            "wrong_password",
            "Username and password do not match any user in this service"
        ),
        (
            "",
            "secret_sauce",
            "Username is required"
        ),
        (
            "standard_user",
            "",
            "Password is required"
        )
    ]
)
def test_invalid_login(page, username, password, expected_error):

    login_page = LoginPage(page)

    login_page.open()

    login_page.enter_username(username)

    login_page.enter_password(password)

    login_page.click_login()

    actual_error = login_page.get_error_message()

    assert expected_error in actual_error
