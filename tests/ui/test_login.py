
from pages.login_page import LoginPage


def test_successful_login(page):

    login_page = LoginPage(page)

    login_page.open()

    login_page.enter_username("standard_user")

    login_page.enter_password("secret_sauce")

    login_page.click_login()

    assert "inventory.html" in page.url

    assert page.locator(".title").inner_text() == "Products"
