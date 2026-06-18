# ============================================================
# config.py — Central configuration for all tests
# ============================================================
# This file stores the website URL and all test credentials.
# Change values here if the site URL or passwords ever change.
# ============================================================

# ----------------------------
# Website URL
# ----------------------------
BASE_URL = "https://www.saucedemo.com"

# ----------------------------
# Test User Credentials
# ----------------------------
# standard_user    → Normal working account (use for most tests)
# locked_out_user  → Account that cannot log in (test error message)
# problem_user     → Account with broken images/buttons (edge case tests)
# performance_glitch_user → Slow login (test loading behavior)

USERS = {
    "standard": {
        "username": "standard_user",
        "password": "secret_sauce"
    },
    "locked": {
        "username": "locked_out_user",
        "password": "secret_sauce"
    },
    "problem": {
        "username": "problem_user",
        "password": "secret_sauce"
    },
    "performance": {
        "username": "performance_glitch_user",
        "password": "secret_sauce"
    }
}

# ----------------------------
# Browser Settings
# ----------------------------
BROWSER = "chrome"           # Options: "chrome" or "firefox"
HEADLESS = False             # Set to True to run without opening browser window
IMPLICIT_WAIT = 10           # Seconds to wait for elements to appear
PAGE_LOAD_TIMEOUT = 30       # Max seconds to wait for a page to load

# ----------------------------
# Checkout Test Data
# ----------------------------
CHECKOUT_INFO = {
    "first_name": "Test",
    "last_name": "User",
    "zip_code": "12345"
}
