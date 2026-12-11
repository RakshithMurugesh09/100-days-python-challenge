url = 'https://secure-retreat-92358.herokuapp.com/'

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(url)

first_name = driver.find_element(By.NAME, "fName")
first_name.click()
first_name.send_keys("Rakshith")

last_name = driver.find_element(By.NAME, "lName")
last_name.click()
last_name.send_keys("M")

email = driver.find_element(By.NAME, "email")
email.click()
email.send_keys("rakshith.m09@gmail.com")

button = driver.find_element(By.CSS_SELECTOR, ".btn-block")
button.click()
