url = 'https://en.wikipedia.org/wiki/Main_Page'

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(url)

# active_editor = driver.find_element(By.ID, "mwDA")
# active_editor.click()
#
# all_portal = driver.find_element(By.LINK_TEXT, "Content portals")
# all_portal.click()
#
# Human_activities = driver.find_element(By.LINK_TEXT, 'Human activities')
# Human_activities.click()

search_bar = driver.find_element(By.XPATH, '//*[@id="p-search"]/a/span[1]')
search_bar.click()

search = driver.find_element(By.NAME, 'search')
search.send_keys('Python', Keys.ENTER)
