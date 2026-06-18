# ============================================================
# base_test.py — Base class for all test files
# ============================================================
# Every test class "inherits" from BaseTest.
# This means every test automatically:
#   1. Opens the Chrome browser before the test
#   2. Closes the browser after the test
# You don't need to repeat this code in every test file.
# ============================================================

import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from utils.config import BROWSER, HEADLESS, IMPLICIT_WAIT, PAGE_LOAD_TIMEOUT


class BaseTest:
    """
    Base test class. All test classes inherit from this.
    Handles browser open/close automatically using pytest fixtures.
    """

    @pytest.fixture(autouse=True)
    def setup_and_teardown(self):
        """
        This runs automatically before and after EVERY test method.
        'autouse=True' means you don't need to call it manually.
        """

        # ── SETUP (runs BEFORE each test) ──────────────────────
        chrome_options = Options()

        if HEADLESS:
            # Run in headless mode = no visible browser window
            chrome_options.add_argument("--headless")

        # These arguments make Chrome more stable in testing environments
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--window-size=1920,1080")

        # webdriver_manager automatically downloads the correct ChromeDriver version
        driver_path = ChromeDriverManager().install()

        # Sometimes webdriver-manager returns a non-executable support file
        # instead of the actual chromedriver binary. Fix that here.
        if not driver_path.lower().endswith("chromedriver.exe"):
            driver_dir = os.path.dirname(driver_path)
            alt_path = os.path.join(driver_dir, "chromedriver.exe")
            if os.path.isfile(alt_path):
                driver_path = alt_path

        self.driver = webdriver.Chrome(
            service=Service(driver_path),
            options=chrome_options
        )

        # Set timeouts
        self.driver.implicitly_wait(IMPLICIT_WAIT)
        self.driver.set_page_load_timeout(PAGE_LOAD_TIMEOUT)

        # Maximize the browser window if supported.
        # Some Chrome/ChromeDriver combinations fail on this command.
        try:
            self.driver.maximize_window()
        except Exception:
            pass

        # 'yield' means: "pause here, run the test, then come back for cleanup"
        yield

        # ── TEARDOWN (runs AFTER each test) ────────────────────
        self.driver.quit()  # Close the browser completely
