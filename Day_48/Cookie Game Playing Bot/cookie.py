URL = "https://orteil.dashnet.org/experiments/cookie/"

from selenium import webdriver
from selenium.webdriver.common.by import By


chrome_option = webdriver.ChromeOptions()
chrome_option.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_option)
driver.get(URL)

n = 5
while n > 0:
    button = driver.find_element(By.ID, "cookie")
    button.click()

