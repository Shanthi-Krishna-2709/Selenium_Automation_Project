# ============================================================
# test_login.py — Test cases for Login functionality
# ============================================================
# TEST CASES COVERED:
#   TC001 - Valid login with standard_user
#   TC002 - Login with locked_out_user (should show error)
#   TC003 - Login with wrong password
#   TC004 - Login with empty username
#   TC005 - Login with empty password
#   TC006 - Login with empty username AND password
#   TC007 - Logout after successful login
# ============================================================

import pytest
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utils.base_test import BaseTest
from utils.config import USERS, BASE_URL


class TestLogin(BaseTest):
    """
    Test suite for Login / Authentication.
    Inherits from BaseTest → browser opens/closes automatically.
    """

    def test_TC001_valid_login(self):
        """
        TC001: Verify that a valid user can log in successfully.
        Expected: User is redirected to the inventory/products page.
        """
        login_page = LoginPage(self.driver)
        login_page.open()

        # Perform login with standard user credentials
        login_page.login(
            USERS["standard"]["username"],
            USERS["standard"]["password"]
        )

        # ── Assertion ──
        # After login, the URL should contain '/inventory.html'
        current_url = login_page.get_current_url()
        assert "inventory.html" in current_url, (
            f"Expected to be on inventory page, but URL was: {current_url}"
        )

    def test_TC002_locked_out_user(self):
        """
        TC002: Verify that a locked account cannot log in.
        Expected: Error message is displayed.
        """
        login_page = LoginPage(self.driver)
        login_page.open()
        login_page.login(
            USERS["locked"]["username"],
            USERS["locked"]["password"]
        )

        # ── Assertion ──
        error_msg = login_page.get_error_message()
        assert "locked out" in error_msg.lower(), (
            f"Expected 'locked out' error, but got: '{error_msg}'"
        )

    def test_TC003_wrong_password(self):
        """
        TC003: Verify login fails with an incorrect password.
        Expected: Error message is displayed, user stays on login page.
        """
        login_page = LoginPage(self.driver)
        login_page.open()
        login_page.login("standard_user", "wrong_password_123")

        # ── Assertions ──
        assert login_page.is_error_displayed(), "Expected error message but none appeared"
        assert "inventory" not in login_page.get_current_url(), (
            "User should NOT have been redirected to inventory page"
        )

    def test_TC004_empty_username(self):
        """
        TC004: Verify login fails when username is left blank.
        Expected: Error message mentioning 'Username is required'.
        """
        login_page = LoginPage(self.driver)
        login_page.open()
        login_page.login("", "secret_sauce")

        error_msg = login_page.get_error_message()
        assert "username is required" in error_msg.lower(), (
            f"Expected 'Username is required' error, but got: '{error_msg}'"
        )

    def test_TC005_empty_password(self):
        """
        TC005: Verify login fails when password is left blank.
        Expected: Error message mentioning 'Password is required'.
        """
        login_page = LoginPage(self.driver)
        login_page.open()
        login_page.login("standard_user", "")

        error_msg = login_page.get_error_message()
        assert "password is required" in error_msg.lower(), (
            f"Expected 'Password is required' error, but got: '{error_msg}'"
        )

    def test_TC006_both_fields_empty(self):
        """
        TC006: Verify login fails when both fields are empty.
        Expected: Error message is displayed.
        """
        login_page = LoginPage(self.driver)
        login_page.open()
        login_page.login("", "")

        assert login_page.is_error_displayed(), (
            "Expected an error message when both fields are empty"
        )

    def test_TC007_logout(self):
        """
        TC007: Verify that a logged-in user can successfully log out.
        Expected: User is redirected back to the login page.
        """
        login_page = LoginPage(self.driver)
        products_page = ProductsPage(self.driver)

        # First, log in
        login_page.open()
        login_page.login(
            USERS["standard"]["username"],
            USERS["standard"]["password"]
        )

        # Then, log out
        products_page.logout()

        # ── Assertion ──
        # After logout, URL should be back to the base login page
        current_url = self.driver.current_url
        assert current_url == BASE_URL + "/" or current_url == BASE_URL, (
            f"Expected to be on login page after logout, but URL was: {current_url}"
        )
