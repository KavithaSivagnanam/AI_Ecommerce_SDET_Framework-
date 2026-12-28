# AI-Powered E-Commerce Test Automation Framework

## Project Overview

A Python-based test automation framework designed to validate e-commerce application functionality through UI and API testing.

## Technologies Used

- Python
- Playwright
- Pytest
- Requests
- Pytest HTML Reports

## Application Under Test

- UI Testing: SauceDemo
- API Testing: JSONPlaceholder

## Testing Coverage

### UI Automation
- Successful login
- Invalid login scenarios
- Product listing validation
- Add products to shopping cart
- Remove products from shopping cart
- Successful checkout
- Negative checkout scenarios

### API Automation
- GET requests
- POST requests
- PUT requests
- DELETE requests
- Invalid and non-existing resource validation

## Framework Design

- Page Object Model (POM)
- Pytest fixtures
- Reusable page classes
- Parameterized test cases
- HTML test reporting

## Installation

Clone the repository and install dependencies:

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Run UI Tests

```bash
python -m pytest tests/ui -v
```

## Run API Tests

```bash
python -m pytest tests_api -v
```

## Generate HTML Report

```bash
python -m pytest tests/ui tests_api -v --html=reports/report.html --self-contained-html
```

## Project Objective

To demonstrate practical skills in UI automation, API testing, test framework development, reusable automation architecture, and test reporting.

## Author

Kavitha Sivagnanam
