# ============================================================
# cart_page.py — Page Object for the Cart Page
# ============================================================

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    """
    Represents the SauceDemo Cart page.
    URL: https://www.saucedemo.com/cart.html
    """

    # ── Element Locators ──────────────────────────────────────
    PAGE_TITLE         = (By.CLASS_NAME, "title")
    CART_ITEMS         = (By.CLASS_NAME, "cart_item")
    ITEM_NAMES         = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES        = (By.CLASS_NAME, "inventory_item_price")
    REMOVE_BUTTONS     = (By.CSS_SELECTOR, "[data-test^='remove']")
    CONTINUE_SHOPPING  = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON    = (By.ID, "checkout")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ── Page Info ─────────────────────────────────────────────

    def get_page_title(self):
        """Return the cart page title text ('Your Cart')."""
        return self.wait.until(EC.visibility_of_element_located(self.PAGE_TITLE)).text

    def get_cart_items(self):
        """Return a list of all cart item WebElements."""
        return self.driver.find_elements(*self.CART_ITEMS)

    def get_cart_item_count(self):
        """Return how many items are currently in the cart."""
        return len(self.get_cart_items())

    def get_cart_item_names(self):
        """Return a list of all product name strings in the cart."""
        return [el.text for el in self.driver.find_elements(*self.ITEM_NAMES)]

    def is_cart_empty(self):
        """Return True if no items are in the cart."""
        return self.get_cart_item_count() == 0

    # ── Actions ───────────────────────────────────────────────

    def remove_first_item(self):
        """Click Remove on the first item in the cart."""
        buttons = self.wait.until(
            EC.presence_of_all_elements_located(self.REMOVE_BUTTONS)
        )
        buttons[0].click()

    def remove_item_by_name(self, product_name):
        """
        Remove a specific item from the cart by product name.
        Example: remove_item_by_name("Sauce Labs Backpack")
        """
        formatted_name = product_name.lower().replace(" ", "-")
        button_locator = (By.CSS_SELECTOR, f"[data-test='remove-{formatted_name}']")
        self.driver.find_element(*button_locator).click()

    def click_continue_shopping(self):
        """Click 'Continue Shopping' to go back to the products page."""
        self.driver.find_element(*self.CONTINUE_SHOPPING).click()

    def click_checkout(self):
        """Click the 'Checkout' button to proceed to checkout."""
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BUTTON)).click()
