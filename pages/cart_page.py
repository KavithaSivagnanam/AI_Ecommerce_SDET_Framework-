class CartPage:

    def __init__(self, page):

        self.page = page

        self.cart_items = page.locator(".cart_item")

        self.product_names = page.locator(".inventory_item_name")

        self.remove_button = page.locator(
            'button[data-test^="remove"]'
        )

    # Get number of products in cart
    def get_cart_item_count(self):

        return self.cart_items.count()

    # Get first product name
    def get_first_product_name(self):

        return self.product_names.first.inner_text()

    # Remove first product
    def remove_first_product(self):

        self.remove_button.first.click()