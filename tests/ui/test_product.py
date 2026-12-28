from pages.login_page import LoginPage
from pages.product_page import ProductPage


def test_product_page_title(page):

    login = LoginPage(page)

    login.open()

    login.enter_username("standard_user")

    login.enter_password("secret_sauce")

    login.click_login()

    product = ProductPage(page)

    assert product.get_page_title() == "Products"


def test_product_count(page):

    login = LoginPage(page)

    login.open()

    login.enter_username("standard_user")

    login.enter_password("secret_sauce")

    login.click_login()

    product = ProductPage(page)

    assert product.get_product_count() == 6


def test_add_product_to_cart(page):

    login = LoginPage(page)

    login.open()

    login.enter_username("standard_user")

    login.enter_password("secret_sauce")

    login.click_login()

    product = ProductPage(page)

    product.add_first_product_to_cart()

    assert product.get_cart_count() == "1"