from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.checkout_page import CheckoutPage


def test_complete_checkout(page):

    # Login
    login = LoginPage(page)

    login.open()

    login.enter_username("standard_user")

    login.enter_password("secret_sauce")

    login.click_login()

    # Add product
    product = ProductPage(page)

    product.add_first_product_to_cart()

    product.open_cart()

    # Checkout
    checkout = CheckoutPage(page)

    checkout.click_checkout()

    checkout.enter_customer_details(
        "Kavitha",
        "S",
        "636001"
    )

    checkout.click_continue()

    # Verify order overview
    assert "checkout-step-two.html" in page.url

    checkout.click_finish()

    # Verify order confirmation
    assert checkout.get_confirmation_message() == "Thank you for your order!"
    
    page.wait_for_timeout(5000)