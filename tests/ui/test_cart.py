from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage


def test_cart_displays_added_product(page):

    login = LoginPage(page)

    login.open()

    login.enter_username("standard_user")

    login.enter_password("secret_sauce")

    login.click_login()

    product = ProductPage(page)

    product.add_first_product_to_cart()

    product.open_cart()

    cart = CartPage(page)

    assert cart.get_cart_item_count() == 1

    assert cart.get_first_product_name() == "Sauce Labs Backpack"


def test_remove_product_from_cart(page):

    login = LoginPage(page)

    login.open()

    login.enter_username("standard_user")

    login.enter_password("secret_sauce")

    login.click_login()

    product = ProductPage(page)

    product.add_first_product_to_cart()

    product.open_cart()

    cart = CartPage(page)

    cart.remove_first_product()

    assert cart.get_cart_item_count() == 0