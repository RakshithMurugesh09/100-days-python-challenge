# Day 48 | Selenium Web Automation & Python Packages

Part of my **100 Days of Python Challenge**. This day includes browser automation with Selenium and exercises on structuring Python applications into packages.

## Project structure

```text
Day_48/
├── Cookie Game Playing Bot/
│   ├── amazon_product.py
│   ├── cookie.py
│   └── selenium_practice.py
├── Structure & Packages/
│   ├── transaction_package/
│   └── main.py
└── transaction_system/
    ├── transaction_package/
    └── main.py
```

## 1. Cookie Game Playing Bot

### `cookie.py` | Automated Cookie Clicker

**Goal:** Use Selenium to play the [Cookie Clicker experiment](https://orteil.dashnet.org/experiments/cookie/) automatically for five minutes.

**Workflow:**
1. Launch Chrome and open Cookie Clicker.
2. Click the cookie continuously.
3. Every five seconds, collect store product IDs and prices.
4. Read the current cookie balance.
5. Find upgrades that cost less than or equal to the balance.
6. Purchase the most expensive affordable upgrade.
7. After five minutes, print the cookies-per-second (CPS) value.

**Important implementation details:**
- Use Selenium locators such as `By.ID`, `By.CSS_SELECTOR`, and `By.TAG_NAME`.
- Convert prices like `1,000` to integers with `.replace(',', '')` and `int()`.
- Map product IDs to prices in a dictionary.
- Choose the highest-priced affordable item using `max(can_upgrade, key=can_upgrade.get)`.
- Skip store elements that do not contain the expected price element.

**Example console output (illustrative):**

```text
Product Catalogue: {'buyCursor': 15, 'buyGrandma': 100}
Available Cookies: 43
Affordable Upgrades: {'buyCursor': 15}
Buying: buyCursor
```

### `amazon_product.py` | Python.org Upcoming Events Scraper

**Goal:** Extract upcoming events from the [Python.org](https://www.python.org/) home page.

Despite its filename, the shared script **does not scrape Amazon products**. It defines an Amazon product URL, but navigates to `python_url` instead.

**Workflow:**
1. Launch Chrome using Selenium WebDriver.
2. Open `https://www.python.org/`.
3. Find event names using `.event-widget li a`.
4. Find event dates using `.event-widget li time`.
5. Pair dates and event names with `zip(times, versions)`.
6. Use `enumerate()` to build a numbered dictionary.
7. Print the dictionary and close the browser with `quit()`.

**Output format:**

```python
{
    0: {"time": "<event date>", "name": "<event name>"},
    1: {"time": "<event date>", "name": "<event name>"}
}
```

The values above are placeholders, not live event data.

**Concepts:** CSS selectors, `find_elements()`, `zip()`, `enumerate()`, nested dictionaries, and browser cleanup.

### `selenium_practice.py` | Automated Form Submission

**Goal:** Practice interacting with a web form using Selenium.

**Workflow:**
1. Open `https://secure-retreat-92358.herokuapp.com/` in Chrome.
2. Find the first-name field using `By.NAME, 'fName'`.
3. Click and fill the first-name field using `.send_keys()`.
4. Find and fill the last-name field using `By.NAME, 'lName'`.
5. Find and fill the email field using `By.NAME, 'email'`.
6. Locate the submit button using `By.CSS_SELECTOR, '.btn-block'`.
7. Click the button to submit the form.

**Concepts:** `find_element()`, `By.NAME`, `By.CSS_SELECTOR`, `.click()`, `.send_keys()`, and automated form interaction.

**Note:** The submitted name and email are hardcoded in the practice script. Replace them with test data before sharing or reusing the script.

## 2. Structure & Packages | Transaction Calculations

**Goal:** Learn how to import reusable functions from a Python package instead of placing all logic in one file.

The provided calculation-oriented `main.py` imports functions from `transaction_package`:

```python
from transaction_package import *
```

It creates three sample transactions:

```python
transactions = [
    {"id": 1, "amount": 1000},
    {"id": 2, "amount": 2000},
    {"id": 3, "amount": 1500}
]
```

It then calls:
- `calculate_total(transactions)` to calculate the total amount.
- `calculate_average(transactions)` to calculate the average amount.
- `validate_transaction(transactions[0])` to validate one transaction.
- `validate_transactions(transactions)` to validate the collection.

**Expected arithmetic for the sample amounts:** Total = `4500`; average = `1500`. Actual validation results depend on the package implementation.

**Concepts:** Python imports, reusable functions, package organization, list-of-dictionaries data, calculations, and validation.

## 3. transaction_system | Transaction Report

**Goal:** Use a function from a Python package to generate a report and handle validation errors.

The provided report-oriented entry-point script creates the same three sample transactions and imports:

```python
from transaction_package import generate_transaction_report
```

Its main execution block is:

```python
if __name__ == "__main__":
    try:
        print(generate_transaction_report(transactions))
    except ValueError as e:
        print(e)
```

**Workflow:**
1. Prepare a list of transactions with IDs and amounts.
2. Import `generate_transaction_report` from the local package.
3. Run the report only when the script is executed directly.
4. Print the report, or print a `ValueError` message if the package raises one.

**Concepts:** Explicit imports, `if __name__ == '__main__'`, modular design, and `try`/`except` error handling.


## Day 48 Learning Summary

| Topic | Skills practiced |
|---|---|
| Browser automation | Chrome WebDriver, navigation, clicks, form submission |
| Web scraping | CSS selectors, event text and date extraction |
| Python collections | Lists, dictionaries, `zip()`, `enumerate()` |
| Game automation | Timers, price comparisons, automated upgrade selection |
| Code organization | Packages, modules, imports, reusable functions |
| Transaction processing | Totals, averages, validation, reporting |
| Error handling | `try`/`except ValueError` |

---
**100 Days of Python Challenge | Day 48**
