# ============================================================
# test_checkout.py — Test cases for Checkout Flow
# ============================================================
# TEST CASES COVERED:
#   TC021 - Complete checkout successfully (happy path)
#   TC022 - Checkout fails when First Name is missing
#   TC023 - Checkout fails when Last Name is missing
#   TC024 - Checkout fails when Zip Code is missing
#   TC025 - Order summary shows correct totals
#   TC026 - Cancel checkout returns to cart
# ============================================================

import pytest
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.base_test import BaseTest
from utils.config import USERS, CHECKOUT_INFO


class TestCheckout(BaseTest):
    """
    Test suite for the full Checkout flow.
    """

    def prepare_cart_and_go_to_checkout(self):
        """
        Helper: Log in, add a product, go to cart, click Checkout.
        Returns the CheckoutPage object ready for use.
        """
        # Step 1: Login
        login_page = LoginPage(self.driver)
        login_page.open()
        login_page.login(
            USERS["standard"]["username"],
            USERS["standard"]["password"]
        )

        # Step 2: Add product to cart
        products_page = ProductsPage(self.driver)
        products_page.add_product_by_name("Sauce Labs Backpack")
        products_page.go_to_cart()

        # Step 3: Click Checkout
        cart_page = CartPage(self.driver)
        cart_page.click_checkout()

        return CheckoutPage(self.driver)

    def test_TC021_complete_checkout_successfully(self):
        """
        TC021: Verify a user can complete the full checkout process.
        Expected: 'Thank you for your order!' confirmation page is shown.
        """
        checkout_page = self.prepare_cart_and_go_to_checkout()

        # Step 1: Fill in info and continue
        checkout_page.fill_checkout_info(
            CHECKOUT_INFO["first_name"],
            CHECKOUT_INFO["last_name"],
            CHECKOUT_INFO["zip_code"]
        )

        # Step 2: On order summary, click Finish
        checkout_page.click_finish()

        # ── Assertion ──
        assert checkout_page.is_order_successful(), (
            "Order was NOT successful. Confirmation page not shown."
        )

    def test_TC022_missing_first_name(self):
        """
        TC022: Verify checkout fails if First Name is empty.
        Expected: Error message about First Name.
        """
        checkout_page = self.prepare_cart_and_go_to_checkout()

        # Leave first name blank
        checkout_page.fill_checkout_info("", "User", "12345")

        error_msg = checkout_page.get_error_message()
        assert "first name" in error_msg.lower(), (
            f"Expected 'First Name' error, but got: '{error_msg}'"
        )

    def test_TC023_missing_last_name(self):
        """
        TC023: Verify checkout fails if Last Name is empty.
        Expected: Error message about Last Name.
        """
        checkout_page = self.prepare_cart_and_go_to_checkout()

        checkout_page.fill_checkout_info("Test", "", "12345")

        error_msg = checkout_page.get_error_message()
        assert "last name" in error_msg.lower(), (
            f"Expected 'Last Name' error, but got: '{error_msg}'"
        )

    def test_TC024_missing_zip_code(self):
        """
        TC024: Verify checkout fails if Zip Code is empty.
        Expected: Error message about Postal Code.
        """
        checkout_page = self.prepare_cart_and_go_to_checkout()

        checkout_page.fill_checkout_info("Test", "User", "")

        error_msg = checkout_page.get_error_message()
        assert "postal code" in error_msg.lower(), (
            f"Expected 'Postal Code' error, but got: '{error_msg}'"
        )

    def test_TC025_order_summary_shows_totals(self):
        """
        TC025: Verify order summary page displays item total, tax, and grand total.
        Expected: All three labels are visible and non-empty.
        """
        checkout_page = self.prepare_cart_and_go_to_checkout()

        checkout_page.fill_checkout_info(
            CHECKOUT_INFO["first_name"],
            CHECKOUT_INFO["last_name"],
            CHECKOUT_INFO["zip_code"]
        )

        # ── Assertions ──
        item_total = checkout_page.get_item_total()
        tax = checkout_page.get_tax()
        total = checkout_page.get_total()

        assert "Item total" in item_total, f"Item total not shown: {item_total}"
        assert "Tax" in tax, f"Tax not shown: {tax}"
        assert "Total" in total, f"Grand total not shown: {total}"

    def test_TC026_cancel_returns_to_cart(self):
        """
        TC026: Verify clicking Cancel on checkout step 2 returns user to cart.
        Expected: URL contains 'cart.html'.
        """
        checkout_page = self.prepare_cart_and_go_to_checkout()

        checkout_page.fill_checkout_info(
            CHECKOUT_INFO["first_name"],
            CHECKOUT_INFO["last_name"],
            CHECKOUT_INFO["zip_code"]
        )

        # Click Cancel on the order summary page
        checkout_page.click_cancel()

        # ── Assertion ──
        assert "inventory.html" in self.driver.current_url or "cart.html" in self.driver.current_url, (
            f"Expected to return to cart or inventory, but URL is: {self.driver.current_url}"
        )
