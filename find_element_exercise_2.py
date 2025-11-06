import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Edge()

driver.get("https://around-v1.nm.tripleten-services.com/signin?lng=en")
time.sleep(5)

elements = driver.find_elements(By.XPATH, ".//img")
assert len(elements) > 1, f"Expected more than 1 <img> element, but found {len(elements)}"

driver.quit()
