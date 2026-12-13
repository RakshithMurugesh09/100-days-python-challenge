url = 'https://www.amazon.in/Samsung-Smartphone-Storage-Snapdragon-ProVisual/dp/B0DSKNLFBG/ref=pd_ci_mcx_mh_mcx_views_0_image?pd_rd_w=5G4Q8&content-id=amzn1.sym.e8c4e9fa-b01e-4fcd-baf4-e39b1f74d04d%3Aamzn1.symc.30e3dbb4-8dd8-4bad-b7a1-a45bcdbc49b8&pf_rd_p=e8c4e9fa-b01e-4fcd-baf4-e39b1f74d04d&pf_rd_r=3NXBKFQG66APV3GQEC00&pd_rd_wg=JyK4U&pd_rd_r=59eb36e5-7a14-44cc-901e-7c22fea9099a&pd_rd_i=B0DSKNLFBG'
python_url = "https://www.python.org/"
from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

drive = webdriver.Chrome(options=chrome_options)
drive.get(python_url)

versions = drive.find_elements(By.CSS_SELECTOR, ".event-widget li a")
times = drive.find_elements(By.CSS_SELECTOR, ".event-widget li time")


event = {}

for index, (time, version) in enumerate(zip(times, versions)):
    event[index] = {
        "time": time.text,
        "name": version.text
    }
print(event)
drive.quit()
