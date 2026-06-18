# ============================================================
# checkout_page.py — Page Object for Checkout Steps
# ============================================================
# SauceDemo has 3 checkout steps:
#   Step 1: Enter personal info (first name, last name, zip)
#   Step 2: Review order summary
#   Step 3: Order confirmation (success page)
# ============================================================

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CheckoutPage:
    """
    Represents all three SauceDemo Checkout pages.
    """

    # ── Step 1: Info Entry ────────────────────────────────────
    FIRST_NAME_INPUT   = (By.ID, "first-name")
    LAST_NAME_INPUT    = (By.ID, "last-name")
    ZIP_CODE_INPUT     = (By.ID, "postal-code")
    CONTINUE_BUTTON    = (By.ID, "continue")
    ERROR_MESSAGE      = (By.CSS_SELECTOR, "[data-test='error']")

    # ── Step 2: Order Summary ─────────────────────────────────
    SUMMARY_ITEMS      = (By.CLASS_NAME, "cart_item")
    ITEM_TOTAL_LABEL   = (By.CLASS_NAME, "summary_subtotal_label")
    TAX_LABEL          = (By.CLASS_NAME, "summary_tax_label")
    TOTAL_LABEL        = (By.CLASS_NAME, "summary_total_label")
    FINISH_BUTTON      = (By.ID, "finish")
    CANCEL_BUTTON      = (By.ID, "cancel")

    # ── Step 3: Confirmation ──────────────────────────────────
    CONFIRM_HEADER     = (By.CLASS_NAME, "complete-header")
    CONFIRM_TEXT       = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BUTTON   = (By.ID, "back-to-products")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ── Step 1 Actions ────────────────────────────────────────

    def enter_first_name(self, first_name):
        field = self.wait.until(EC.presence_of_element_located(self.FIRST_NAME_INPUT))
        field.clear()
        field.send_keys(first_name)

    def enter_last_name(self, last_name):
        self.driver.find_element(*self.LAST_NAME_INPUT).send_keys(last_name)

    def enter_zip_code(self, zip_code):
        self.driver.find_element(*self.ZIP_CODE_INPUT).send_keys(zip_code)

    def click_continue(self):
        """Click Continue after filling in personal info."""
        self.driver.find_element(*self.CONTINUE_BUTTON).click()

    def fill_checkout_info(self, first_name, last_name, zip_code):
        """
        Fill all three info fields and click Continue.
        This is a convenience method combining all steps.
        """
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_zip_code(zip_code)
        self.click_continue()

    def get_error_message(self):
        """Return error text if a field is missing or invalid."""
        try:
            return self.wait.until(
                EC.visibility_of_element_located(self.ERROR_MESSAGE)
            ).text
        except Exception:
            return ""

    # ── Step 2 Actions ────────────────────────────────────────

    def get_item_total(self):
        """Return item total text (e.g., 'Item total: $29.99')."""
        return self.driver.find_element(*self.ITEM_TOTAL_LABEL).text

    def get_tax(self):
        """Return tax text (e.g., 'Tax: $2.40')."""
        return self.driver.find_element(*self.TAX_LABEL).text

    def get_total(self):
        """Return final total text (e.g., 'Total: $32.39')."""
        return self.driver.find_element(*self.TOTAL_LABEL).text

    def click_finish(self):
        """Click the Finish button to complete the order."""
        self.wait.until(EC.element_to_be_clickable(self.FINISH_BUTTON)).click()

    def click_cancel(self):
        """Click Cancel to go back without placing the order."""
        self.driver.find_element(*self.CANCEL_BUTTON).click()

    # ── Step 3 Actions ────────────────────────────────────────

    def get_confirmation_header(self):
        """Return the success header text (e.g., 'Thank you for your order!')."""
        return self.wait.until(
            EC.visibility_of_element_located(self.CONFIRM_HEADER)
        ).text

    def is_order_successful(self):
        """Return True if the success/confirmation page is displayed."""
        try:
            header = self.get_confirmation_header()
            return "Thank you" in header
        except Exception:
            return False

    def click_back_home(self):
        """Click 'Back Home' to return to the products page."""
        self.driver.find_element(*self.BACK_HOME_BUTTON).click()
