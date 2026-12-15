# SauceDemo QA Automation

[![QA Automation](https://github.com/jessehuerta/saucedemo-qa-automation/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/jessehuerta/saucedemo-qa-automation/actions/workflows/ci.yml)

An automated UI test suite for [SauceDemo](https://www.saucedemo.com/),
built with Python, Selenium WebDriver, and pytest. The suite uses the
Page Object Model to keep page interactions reusable and assertions in
the tests.

## Requirements

- Python 3
- Google Chrome
- Internet access to SauceDemo

## Run the tests

From the project root, run these commands in Windows PowerShell:

```powershell
py -m pip install selenium pytest
py -m pytest -v --tb=short .\pages\tests
```

## Test coverage

| Area | Verified behavior | Test cases |
| --- | --- | ---: |
| Login | A valid user can sign in | 1 |
| Inventory | An authenticated user can access the inventory page | 1 |
| Cart | The cart count updates when adding one, two, or three products | 3 |
| Cart | Removing a product updates the count and leaves the expected item in the cart | 1 |
| Checkout | The Checkout button opens the customer information page | 1 |
| Checkout validation | A missing postal code triggers the required-field error | 1 |
| Purchase | Valid checkout information opens the order overview, and finishing the order displays the confirmation | 1 |

Latest verified result: **9 passed**.