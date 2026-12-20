from selenium import webdriver
from selenium.webdriver.common.by import By
import time

URL = "https://orteil.dashnet.org/experiments/cookie/"

chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_option)
driver.get(URL)

# 5 seconds from now
five_seconds = time.time() + 5

# 5 minutes from now
five_minutes = time.time() + 60 * 5

cookie = driver.find_element(By.ID, "cookie")

while True:

    # Stop after 5 minutes
    if time.time() >= five_minutes:
        cookies_per_second = driver.find_element(By.ID, "cps")
        print(f"Cookies per second: {cookies_per_second.text}")
        break

    cookie.click()

    if time.time() >= five_seconds:

        product_catalogue = {}

        products = driver.find_elements(By.CSS_SELECTOR, "#store div[id^='buy']")

        for product in products:
            price_elements = product.find_elements(By.TAG_NAME, "b")

            # Skip products without price elements
            if not price_elements:
                continue

            price = (price_elements[0].text.split("-")[-1].replace(",", "").strip())

            if price.isdigit():
                product_catalogue[product.get_attribute("id")] = int(price)

        print("Product Catalogue:", product_catalogue)

        # Get available cookies
        find_cookie_money = driver.find_element(By.ID, "money")

        cookie_price = int(find_cookie_money.text.replace(",", ""))

        print("Available Cookies:", cookie_price)

        # Find affordable upgrades
        can_upgrade = {}

        for product_id, price in product_catalogue.items():

            if price <= cookie_price:
                can_upgrade[product_id] = price

        print("Affordable Upgrades:", can_upgrade)

        # Buy the most expensive affordable upgrade
        if can_upgrade:

            most_expensive_item = max(can_upgrade, key=can_upgrade.get)

            print("Buying:", most_expensive_item)

            buy_upgrade = driver.find_element(By.ID, most_expensive_item)
            buy_upgrade.click()

        else:
            print("No affordable upgrades available")

        five_seconds = time.time() + 5