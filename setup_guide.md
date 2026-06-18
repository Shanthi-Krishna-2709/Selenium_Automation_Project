# Complete Setup Guide — SauceDemo Testing Project

## Prerequisites

### 1. Install Python 3.8 or higher
- Download: https://www.python.org/downloads/
- During install, check ✅ "Add Python to PATH"
- Verify: open terminal → type `python --version`

### 2. Install Google Chrome
- Download: https://www.google.com/chrome/

### 3. Install Git (optional, for version control)
- Download: https://git-scm.com/downloads

---

## Project Setup

### Step 1: Open Terminal / Command Prompt
- Windows: Press `Win + R` → type `cmd` → Enter
- Mac: Press `Cmd + Space` → type `Terminal` → Enter

### Step 2: Navigate to the Project Folder
```bash
cd path/to/saucedemo_testing_project
```

### Step 3: Install Python Dependencies
```bash
pip install -r requirements.txt
```
This installs: Selenium, Pytest, pytest-html, webdriver-manager

> **Note:** `webdriver-manager` automatically downloads the correct ChromeDriver.
> You do NOT need to manually install ChromeDriver!

---

## Running the Tests

### Run All Tests (with HTML report)
```bash
cd selenium_tests
pytest tests/ -v --html=../reports/report.html
```
- `-v` = verbose mode (shows each test name and result)
- `--html=...` = generates an HTML report you can open in a browser

### Run a Specific Test File
```bash
pytest tests/test_login.py -v
pytest tests/test_products.py -v
pytest tests/test_cart.py -v
pytest tests/test_checkout.py -v
```

### Run a Specific Test Case
```bash
pytest tests/test_login.py::TestLogin::test_TC001_valid_login -v
```

### Run Tests in Headless Mode (no browser window)
Open `selenium_tests/utils/config.py` and change:
```python
HEADLESS = True
```

### Run Tests in Parallel (faster)
```bash
pytest tests/ -v -n 2   # Runs 2 tests at the same time
```

---

## Viewing the HTML Report

After running tests with `--html=../reports/report.html`:
1. Navigate to the `reports/` folder
2. Open `report.html` in your browser
3. See a full breakdown of passed/failed tests

---

## Postman Setup

1. Download Postman: https://www.postman.com/downloads/
2. Open Postman → Click **Import** (top left)
3. Select file: `postman/SauceDemo_API_Tests.postman_collection.json`
4. Click the collection → Click **Run collection**
5. Review test results in the right panel

---

## SQL Setup

1. Install MySQL: https://dev.mysql.com/downloads/mysql/
   OR use an online SQL editor like: https://sqliteonline.com/
2. Open `sql/saucedemo_test_queries.sql`
3. Run Section 1 (CREATE TABLE) first
4. Run Section 2 (INSERT data)
5. Run any queries from Section 3 to verify data

---

## Jira Setup

1. Create a free Jira account: https://www.atlassian.com/software/jira
2. Create a new project (Software → Scrum or Kanban)
3. Open `jira_docs/jira_test_cases.txt`
4. For each test case:
   - Click **Create** in Jira
   - Set Issue Type = Story (or Test if available)
   - Paste the title, steps, and expected result
   - Add labels: saucedemo, regression
5. For bug reports, use `jira_docs/bug_report_templates.txt`
   - Set Issue Type = Bug

---

## Troubleshooting

### "ChromeDriver not found" error
→ The `webdriver-manager` package should handle this automatically.
  If it fails, manually download ChromeDriver matching your Chrome version:
  https://chromedriver.chromium.org/downloads
  Place it in your PATH or in the project root folder.

### "ModuleNotFoundError: No module named 'selenium'"
→ Run: `pip install -r requirements.txt` again

### Tests fail with "TimeoutException"
→ Your internet may be slow. Open `config.py` and increase:
  ```python
  IMPLICIT_WAIT = 20
  PAGE_LOAD_TIMEOUT = 60
  ```

### Chrome window opens but nothing happens
→ Make sure you're running from inside the `selenium_tests/` folder:
  ```bash
  cd selenium_tests
  pytest tests/ -v
  ```
