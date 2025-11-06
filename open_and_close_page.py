import time
from selenium import webdriver

driver = webdriver.Edge()
driver.maximize_window()

time.sleep(5)
driver.get("https://around-v1.nm.tripleten-services.com/signin?lng=es")
current_url = driver.current_url
assert "/signin" in current_url

driver.quit()
