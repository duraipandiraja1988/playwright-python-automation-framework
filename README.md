# Playwright Python Automation Framework

A clean, beginner-friendly UI and API automation framework built with **Playwright**, **Python**, and **Pytest**, using the **Page Object Model (POM)** design pattern.

## Features

- UI automation with Playwright (Chromium, Firefox, WebKit)
- Page Object Model for maintainable tests
- API testing with Playwright's request context
- HTML test reports with pytest-html
- Screenshots on failure
- Environment-based configuration with `.env`
- Parallel test execution support with pytest-xdist

## Project Structure

```text
playwright-python-automation-framework/
├── pages/
│   ├── __init__.py
│   ├── base_page.py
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

## Tech Stack

- Python 3.10+
- Playwright
- Pytest
- pytest-html
- pytest-xdist
- python-dotenv

## Author

Ambika — Playwright Python Automation Test Engineer
