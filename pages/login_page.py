# ============================================================
# login_page.py — Page Object for the Login Page
# ============================================================
# PAGE OBJECT MODEL (POM) CONCEPT:
#   Instead of writing locators (CSS selectors, IDs) directly
#   inside test files, we put them here in a "Page" class.
#   Benefits:
#     - If the website changes an element, you fix it in ONE place
#     - Test files stay clean and readable
#     - Easy to reuse actions across multiple tests
# ============================================================

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config import BASE_URL


class LoginPage:
    """
    Represents the SauceDemo Login page.
    Contains all element locators and actions for login.
    """

    # ── Element Locators ──────────────────────────────────────
    # By.ID means we're finding elements by their HTML 'id' attribute
    USERNAME_INPUT    = (By.ID, "user-name")
    PASSWORD_INPUT    = (By.ID, "password")
    LOGIN_BUTTON      = (By.ID, "login-button")
    ERROR_MESSAGE     = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        """
        Initialize the page with the Selenium WebDriver instance.
        'driver' is the browser controller (Chrome/Firefox).
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # Wait up to 10 seconds for elements

    # ── Actions ───────────────────────────────────────────────

    def open(self):
        """Navigate the browser to the login page."""
        self.driver.get(BASE_URL)

    def enter_username(self, username):
        """Type a username into the username input field."""
        # Find the field, clear any existing text, then type
        field = self.wait.until(EC.presence_of_element_located(self.USERNAME_INPUT))
        field.clear()
        field.send_keys(username)

    def enter_password(self, password):
        """Type a password into the password input field."""
        field = self.driver.find_element(*self.PASSWORD_INPUT)
        field.clear()
        field.send_keys(password)

    def click_login(self):
        """Click the Login button."""
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def login(self, username, password):
        """
        Complete login: enter username + password + click login.
        This is a convenience method that combines all 3 steps.
        Usage: login_page.login("standard_user", "secret_sauce")
        """
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def get_error_message(self):
        """
        Read and return the error message text shown after a failed login.
        Returns empty string if no error is shown.
        """
        try:
            error = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE))
            return error.text
        except Exception:
            return ""

    def is_error_displayed(self):
        """Return True if an error message is visible on the page."""
        return self.get_error_message() != ""

    def get_current_url(self):
        """Return the browser's current URL (used to check if login succeeded)."""
        return self.driver.current_url
