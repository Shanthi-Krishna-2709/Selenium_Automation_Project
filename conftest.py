# ============================================================
# conftest.py — Pytest configuration file
# ============================================================
# Pytest automatically looks for this file.
# It tells pytest where to find our modules (pages, utils).
# ============================================================

import sys
import os

# Add the selenium_tests folder to Python's search path
# so that 'from pages.login_page import LoginPage' works
sys.path.insert(0, os.path.dirname(__file__))
