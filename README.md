# 🧪 SauceDemo Testing Project

A complete, ready-to-use software testing project for [https://www.saucedemo.com](https://www.saucedemo.com)

## 📁 Project Structure

```
saucedemo_testing_project/
├── selenium_tests/
│   ├── pages/          ← Page Object Model (POM) classes
│   ├── tests/          ← Test scripts (Login, Products, Cart, Checkout)
│   └── utils/          ← Config, helpers, base test class
├── postman/            ← Postman collection (API tests)
├── sql/                ← SQL queries for test data validation
├── jira_docs/          ← Jira test cases & bug report templates
├── docs/               ← Setup & how-to guides
├── reports/            ← Auto-generated HTML test reports (after run)
├── requirements.txt    ← Python dependencies
└── README.md           ← This file
```

---

## ⚙️ Setup Instructions

### 1. Install Python (3.8+)
Download from https://www.python.org/downloads/

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Install ChromeDriver
- Download from: https://chromedriver.chromium.org/downloads
- Match your Chrome browser version
- Add to your system PATH

### 4. Run All Tests
```bash
cd selenium_tests
pytest tests/ -v --html=../reports/report.html
```

### 5. Run a Specific Test File
```bash
pytest tests/test_login.py -v
pytest tests/test_products.py -v
pytest tests/test_cart.py -v
pytest tests/test_checkout.py -v
```

---

## 🔑 Test Credentials (SauceDemo)

| Username             | Password     | Status  |
|----------------------|--------------|---------|
| standard_user        | secret_sauce | ✅ Valid  |
| locked_out_user      | secret_sauce | ❌ Locked |
| problem_user         | secret_sauce | ⚠️ Buggy  |
| performance_glitch_user | secret_sauce | 🐢 Slow  |

---

## 📦 Tools Used

| Tool       | Purpose                          |
|------------|----------------------------------|
| Selenium   | Browser automation (UI tests)    |
| Pytest     | Test runner & assertions         |
| Postman    | API testing                      |
| SQL        | Test data queries & validation   |
| Jira       | Test case & bug tracking         |

---

## 📊 Test Coverage

- ✅ Login (valid, invalid, locked user)
- ✅ Product listing & sorting
- ✅ Add/remove items from cart
- ✅ Full checkout flow
- ✅ Postman API collection (5 requests)
- ✅ SQL queries (users, orders, products)
- ✅ Jira test cases (15 scenarios)
- ✅ Bug report templates
