
class LoginPage:

    def __init__(self, page):

        self.page = page

        # Login page locators
        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_button = page.locator("#login-button")

        self.error_message = page.locator(
            '[data-test="error"]'
        )

    # Open login page
    def open(self):
        self.page.goto("https://www.saucedemo.com/")

    # Enter username
    def enter_username(self, username):
        self.username.fill(username)

    # Enter password
    def enter_password(self, password):
        self.password.fill(password)

    # Click login button
    def click_login(self):
        self.login_button.click()

    # Get error message
    def get_error_message(self):
        return self.error_message.inner_text()
