# Day 47: Amazon Price Tracker & Mocking and Test Isolation

This repository contains two Python exercises from Day 47 of my 100 Days of Python challenge: an Amazon Price Tracker and a Mocking & Test Isolation exercise.

## Project Structure

```text
Day_47/
├── Amazon Price Tracker/
│   └── main.py
├── Mocking & Test Isolation/
│   └── main.py
└── README.md
```

## 1. Amazon Price Tracker

A Python project for checking an Amazon product price against a target price, with the option to send a notification when the price drops.

**Concepts:** HTTP requests, HTML parsing, BeautifulSoup, price comparison, and email notifications.

**Typical workflow:**
1. Request the product page.
2. Parse the HTML and extract the price.
3. Compare the current price with a target.
4. Trigger an alert if the configured condition is met.

**Common dependencies:**
```bash
pip install requests beautifulsoup4
```

**Run:**
```bash
cd "Amazon Price Tracker"
python main.py
```

## 2. Mocking & Test Isolation

An exercise in testing Python code independently of external services by replacing real dependencies with controlled mock objects.

**Concepts:** unit tests, `unittest.mock`, patching, mock return values, and dependency isolation.

**Why mock?**
- Avoid real network or database calls during tests.
- Make tests faster and repeatable.
- Simulate success and failure scenarios reliably.

**Run:**
```bash
cd "Mocking & Test Isolation"
python main.py
```

## Security

Keep credentials and API keys out of source code. Use environment variables and exclude local secrets such as `.env` from Git.

---
## Learning Outcomes

- Practice web scraping and price comparison.
- Understand how to isolate dependencies in tests.
- Improve reliability and maintainability of Python projects.

---