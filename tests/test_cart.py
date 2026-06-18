# ============================================================
# test_cart.py — Test cases for Shopping Cart functionality
# ============================================================
# TEST CASES COVERED:
#   TC015 - Add one item to cart
#   TC016 - Cart badge shows correct count
#   TC017 - Add multiple items to cart
#   TC018 - Remove item from cart
#   TC019 - Cart is empty after removing all items
#   TC020 - Continue shopping returns to products page
# ============================================================

import pytest
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from utils.base_test import BaseTest
from utils.config import USERS


class TestCart(BaseTest):
    """
    Test suite for Shopping Cart operations.
    """

    def login_and_go_to_products(self):
        """Helper: log in and return products page object."""
        login_page = LoginPage(self.driver)
        login_page.open()
        login_page.login(
            USERS["standard"]["username"],
            USERS["standard"]["password"]
        )
        return ProductsPage(self.driver)

    def test_TC015_add_one_item_to_cart(self):
        """
        TC015: Verify adding one item to the cart works.
        Expected: Cart badge shows '1', cart page shows the item.
        """
        products_page = self.login_and_go_to_products()

        # Add the first product to cart
        products_page.add_first_product_to_cart()

        # Navigate to cart
        products_page.go_to_cart()
        cart_page = CartPage(self.driver)

        # ── Assertions ──
        assert cart_page.get_cart_item_count() == 1, "Expected 1 item in the cart"

    def test_TC016_cart_badge_count(self):
        """
        TC016: Verify the cart icon badge number matches items added.
        Expected: After adding 1 item, badge shows '1'.
        """
        products_page = self.login_and_go_to_products()
        products_page.add_first_product_to_cart()

        # Check the badge on the cart icon
        badge_count = products_page.get_cart_item_count()
        assert badge_count == 1, (
            f"Expected cart badge to show 1, but it showed: {badge_count}"
        )

    def test_TC017_add_multiple_items(self):
        """
        TC017: Verify adding multiple items to the cart.
        Expected: Cart shows all added items.
        """
        products_page = self.login_and_go_to_products()

        # Add two specific products by name
        products_page.add_product_by_name("Sauce Labs Backpack")
        products_page.add_product_by_name("Sauce Labs Bike Light")

        # Badge should show 2
        badge_count = products_page.get_cart_item_count()
        assert badge_count == 2, f"Expected 2 items in cart, got: {badge_count}"

        # Go to cart and verify both items are there
        products_page.go_to_cart()
        cart_page = CartPage(self.driver)

        assert cart_page.get_cart_item_count() == 2, (
            "Expected 2 items in cart page, but found different count"
        )

    def test_TC018_remove_item_from_cart(self):
        """
        TC018: Verify removing an item from the cart works.
        Expected: After removing 1 of 2 items, cart shows 1 item.
        """
        products_page = self.login_and_go_to_products()

        # Add two items
        products_page.add_product_by_name("Sauce Labs Backpack")
        products_page.add_product_by_name("Sauce Labs Bike Light")
        products_page.go_to_cart()

        cart_page = CartPage(self.driver)

        # Remove the first item
        cart_page.remove_item_by_name("Sauce Labs Backpack")

        # ── Assertion ──
        assert cart_page.get_cart_item_count() == 1, (
            "Expected 1 item after removing one, but count is different"
        )

    def test_TC019_cart_empty_after_all_removed(self):
        """
        TC019: Verify cart becomes empty after removing all items.
        Expected: Cart shows no items.
        """
        products_page = self.login_and_go_to_products()

        # Add one item
        products_page.add_product_by_name("Sauce Labs Backpack")
        products_page.go_to_cart()

        cart_page = CartPage(self.driver)

        # Remove the only item
        cart_page.remove_item_by_name("Sauce Labs Backpack")

        # ── Assertion ──
        assert cart_page.is_cart_empty(), "Cart should be empty but still has items"

    def test_TC020_continue_shopping_returns_to_products(self):
        """
        TC020: Verify 'Continue Shopping' button goes back to products page.
        Expected: URL contains 'inventory.html' after clicking button.
        """
        products_page = self.login_and_go_to_products()
        products_page.add_first_product_to_cart()
        products_page.go_to_cart()

        cart_page = CartPage(self.driver)
        cart_page.click_continue_shopping()

        # ── Assertion ──
        assert "inventory.html" in self.driver.current_url, (
            f"Expected to return to products page, but URL is: {self.driver.current_url}"
        )
