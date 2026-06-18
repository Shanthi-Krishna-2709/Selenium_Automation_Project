# ============================================================
# test_products.py — Test cases for Product Listing & Sorting
# ============================================================
# TEST CASES COVERED:
#   TC008 - Products page loads with items displayed
#   TC009 - Exactly 6 products are shown
#   TC010 - Sort by Name A-Z
#   TC011 - Sort by Name Z-A
#   TC012 - Sort by Price (Low to High)
#   TC013 - Sort by Price (High to Low)
#   TC014 - Product page title is 'Products'
# ============================================================

import pytest
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utils.base_test import BaseTest
from utils.config import USERS


class TestProducts(BaseTest):
    """
    Test suite for Product Listing and Sorting.
    Each test logs in first, then tests product features.
    """

    def login_as_standard_user(self):
        """Helper method: log in before each test."""
        login_page = LoginPage(self.driver)
        login_page.open()
        login_page.login(
            USERS["standard"]["username"],
            USERS["standard"]["password"]
        )
        return ProductsPage(self.driver)

    def test_TC008_products_page_loads(self):
        """
        TC008: Verify the products page loads after login.
        Expected: Page title shows 'Products'.
        """
        products_page = self.login_as_standard_user()

        title = products_page.get_page_title()
        assert title == "Products", (
            f"Expected page title 'Products', but got: '{title}'"
        )

    def test_TC009_product_count(self):
        """
        TC009: Verify exactly 6 products are displayed.
        Expected: 6 items visible on the inventory page.
        """
        products_page = self.login_as_standard_user()

        count = products_page.get_product_count()
        assert count == 6, f"Expected 6 products, but found: {count}"

    def test_TC010_sort_name_a_to_z(self):
        """
        TC010: Verify sorting by Name A-Z shows products in alphabetical order.
        Expected: Product names list == sorted(product names list).
        """
        products_page = self.login_as_standard_user()
        products_page.sort_products("az")

        names = products_page.get_all_product_names()
        sorted_names = sorted(names)

        assert names == sorted_names, (
            f"Products are NOT sorted A-Z.\n"
            f"Actual:   {names}\n"
            f"Expected: {sorted_names}"
        )

    def test_TC011_sort_name_z_to_a(self):
        """
        TC011: Verify sorting by Name Z-A shows products in reverse alphabetical order.
        Expected: Product names list == reverse sorted(product names list).
        """
        products_page = self.login_as_standard_user()
        products_page.sort_products("za")

        names = products_page.get_all_product_names()
        sorted_names = sorted(names, reverse=True)

        assert names == sorted_names, (
            f"Products are NOT sorted Z-A.\n"
            f"Actual:   {names}\n"
            f"Expected: {sorted_names}"
        )

    def test_TC012_sort_price_low_to_high(self):
        """
        TC012: Verify sorting by Price Low-to-High.
        Expected: Prices increase from first to last product.
        """
        products_page = self.login_as_standard_user()
        products_page.sort_products("lohi")

        prices = products_page.get_all_product_prices()
        sorted_prices = sorted(prices)

        assert prices == sorted_prices, (
            f"Products are NOT sorted by price (low to high).\n"
            f"Actual:   {prices}\n"
            f"Expected: {sorted_prices}"
        )

    def test_TC013_sort_price_high_to_low(self):
        """
        TC013: Verify sorting by Price High-to-Low.
        Expected: Prices decrease from first to last product.
        """
        products_page = self.login_as_standard_user()
        products_page.sort_products("hilo")

        prices = products_page.get_all_product_prices()
        sorted_prices = sorted(prices, reverse=True)

        assert prices == sorted_prices, (
            f"Products are NOT sorted by price (high to low).\n"
            f"Actual:   {prices}\n"
            f"Expected: {sorted_prices}"
        )

    def test_TC014_product_names_not_empty(self):
        """
        TC014: Verify all products have non-empty names.
        Expected: No product with a blank or missing name.
        """
        products_page = self.login_as_standard_user()
        names = products_page.get_all_product_names()

        for name in names:
            assert name.strip() != "", f"Found a product with an empty name!"
