# Playwright Python Automation Framework

A clean, beginner-friendly UI and API automation framework built with **Playwright**, **Python**, and **Pytest**, using the **Page Object Model (POM)** design pattern.

## Features

- UI automation with Playwright (Chromium, Firefox, WebKit)
- BDD with Cucumber-style Gherkin feature files, run by Behave
- Page Object Model for maintainable tests
- API testing with Playwright's request context
- HTML test reports with pytest-html
- Extent Report style dashboard (`utils/extent_report.py`) generated
  automatically after every Pytest and Behave run
- Screenshots on failure
- Environment-based configuration with `.env`
- Parallel test execution support with pytest-xdist

## Project Structure

```text
playwright-python-automation-framework/
├── features/                  # Cucumber / BDD sample project
│   ├── cart.feature
│   ├── environment.py         # Behave hooks (browser setup/teardown)
│   ├── login.feature
│   └── steps/
│       ├── cart_steps.py
│       └── login_steps.py
├── pages/
│   ├── __init__.py
│   ├── base_page.py
│   ├── inventory_page.py
│   └── login_page.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_api.py
│   └── test_login.py
├── utils/
│   ├── __init__.py
│   └── config.py
├── .env.example
├── .gitignore
├── pytest.ini
├── README.md
└── requirements.txt
```

## Setup

```bash
git clone https://github.com/<your-username>/playwright-python-automation-framework.git
cd playwright-python-automation-framework
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
playwright install
cp .env.example .env
```

Update `.env` with your application URL and test credentials. Never commit real passwords.

## Run Tests

```bash
pytest                          # run all tests
pytest tests/test_login.py      # run UI tests
pytest tests/test_api.py        # run API tests
pytest --headed                 # run with visible browser
pytest -n auto                  # run in parallel
pytest --html=reports/report.html --self-contained-html
```

## Run BDD (Cucumber) Tests

Feature files are written in Gherkin (`features/*.feature`). Step definitions
in `features/steps/` call Page Objects in `pages/` — locators never live in
step definitions.

```bash
behave                          # run all feature files
behave features/login.feature   # run one feature
behave --tags=@smoke            # run smoke scenarios only
HEADLESS=false behave           # run with visible browser
```

## Extent Report

An Extent-style HTML report is generated automatically after each run —
no extra command or dependency needed:

- Pytest run → `reports/extent-report.html`
- Behave (BDD) run → `reports/extent-bdd-report.html`

The report shows total / passed / failed / skipped counts, pass-rate bar,
and a detailed table with each test's status, duration, BDD steps and
error details for failures. Open the HTML file in any browser to view it.

## Tech Stack

- Python 3.10+
- Playwright
- Pytest
- pytest-html
- pytest-xdist
- python-dotenv
- Behave (Cucumber BDD for Python)

## Author

Ambika — Playwright Python Automation Test Engineer
