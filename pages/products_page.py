# ============================================================
# products_page.py — Page Object for the Products/Inventory Page
# ============================================================

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class ProductsPage:
    """
    Represents the SauceDemo Products (Inventory) page.
    URL: https://www.saucedemo.com/inventory.html
    """

    # ── Element Locators ──────────────────────────────────────
    PAGE_TITLE         = (By.CLASS_NAME, "title")
    PRODUCT_ITEMS      = (By.CLASS_NAME, "inventory_item")
    PRODUCT_NAMES      = (By.CLASS_NAME, "inventory_item_name")
    PRODUCT_PRICES     = (By.CLASS_NAME, "inventory_item_price")
    SORT_DROPDOWN      = (By.CLASS_NAME, "product_sort_container")
    ADD_TO_CART_BTNS   = (By.CSS_SELECTOR, "[data-test^='add-to-cart']")
    CART_BADGE         = (By.CLASS_NAME, "shopping_cart_badge")
    CART_ICON          = (By.CLASS_NAME, "shopping_cart_link")
    BURGER_MENU        = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK        = (By.ID, "logout_sidebar_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ── Page Info ─────────────────────────────────────────────

    def get_page_title(self):
        """Return the text of the page heading (e.g., 'Products')."""
        return self.wait.until(EC.visibility_of_element_located(self.PAGE_TITLE)).text

    def get_product_count(self):
        """Return how many products are shown on the page."""
        return len(self.driver.find_elements(*self.PRODUCT_ITEMS))

    def get_all_product_names(self):
        """Return a list of all product name strings."""
        elements = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [el.text for el in elements]

    def get_all_product_prices(self):
        """
        Return a list of product prices as floats (e.g., [7.99, 9.99]).
        The '$' sign is stripped so you can compare numbers.
        """
        elements = self.driver.find_elements(*self.PRODUCT_PRICES)
        # Strip the '$' and convert to float for easy comparison
        return [float(el.text.replace("$", "")) for el in elements]

    # ── Sorting ───────────────────────────────────────────────

    def sort_products(self, sort_option):
        """
        Sort products using the dropdown menu.
        sort_option values:
          "az"    → Name (A to Z)
          "za"    → Name (Z to A)
          "lohi"  → Price (low to high)
          "hilo"  → Price (high to low)
        """
        dropdown_element = self.wait.until(
            EC.presence_of_element_located(self.SORT_DROPDOWN)
        )
        # Select class makes it easy to choose dropdown options
        select = Select(dropdown_element)
        select.select_by_value(sort_option)

    # ── Cart Actions ──────────────────────────────────────────

    def add_first_product_to_cart(self):
        """Click 'Add to cart' for the first product in the list."""
        buttons = self.wait.until(
            EC.presence_of_all_elements_located(self.ADD_TO_CART_BTNS)
        )
        buttons[0].click()

    def add_product_by_name(self, product_name):
        """
        Add a specific product to the cart by its name.
        Example: add_product_by_name("Sauce Labs Backpack")
        """
        # Build a specific locator for the add button of this product
        # The data-test attribute follows the pattern: add-to-cart-sauce-labs-backpack
        formatted_name = product_name.lower().replace(" ", "-")
        button_locator = (By.CSS_SELECTOR, f"[data-test='add-to-cart-{formatted_name}']")
        self.driver.find_element(*button_locator).click()

    def get_cart_item_count(self):
        """
        Return the number shown on the cart badge (e.g., 2).
        Returns 0 if the cart is empty (badge not visible).
        """
        try:
            badge = self.driver.find_element(*self.CART_BADGE)
            return int(badge.text)
        except Exception:
            return 0

    def go_to_cart(self):
        """Click the shopping cart icon to navigate to the cart page."""
        self.driver.find_element(*self.CART_ICON).click()

    # ── Navigation ────────────────────────────────────────────

    def logout(self):
        """Open the sidebar menu and click Logout."""
        self.driver.find_element(*self.BURGER_MENU).click()
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT_LINK)).click()
