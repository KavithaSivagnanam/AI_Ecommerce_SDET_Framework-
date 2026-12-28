
class ProductPage:

    def __init__(self, page):

        self.page = page

        # Product page locators
        self.page_title = page.locator(".title")

        self.product_items = page.locator(".inventory_item")

        self.cart_badge = page.locator(".shopping_cart_badge")

        self.cart_icon = page.locator(".shopping_cart_link")

    # Get page heading
    def get_page_title(self):

        return self.page_title.inner_text()

    # Get total number of products
    def get_product_count(self):

        self.product_items.first.wait_for(state="visible")

        return self.product_items.count()

    # Add first product to cart
    def add_first_product_to_cart(self):

        self.product_items.first.locator(
            "button"
        ).click()

    # Get cart item count
    def get_cart_count(self):

        if self.cart_badge.count() > 0:

            return self.cart_badge.inner_text()

        return "0"

    # Open shopping cart
    def open_cart(self):

        self.cart_icon.click()
