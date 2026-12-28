import pytest

from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.checkout_page import CheckoutPage


@pytest.mark.parametrize(
    "first_name, last_name, postal_code, expected_error",
    [
        ("", "S", "636001", "First Name is required"),
        ("Kavitha", "", "636001", "Last Name is required"),
        ("Kavitha", "S", "", "Postal Code is required")
    ]
)
def test_checkout_required_fields(
    page,
    first_name,
    last_name,
    postal_code,
    expected_error
):

    login = LoginPage(page)

    login.open()
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    product = ProductPage(page)

    product.add_first_product_to_cart()
    product.open_cart()

    checkout = CheckoutPage(page)

    checkout.click_checkout()

    checkout.enter_customer_details(
        first_name,
        last_name,
        postal_code
    )

    checkout.click_continue()

    error_message = page.locator(
        '[data-test="error"]'
    ).inner_text()

    assert expected_error in error_message