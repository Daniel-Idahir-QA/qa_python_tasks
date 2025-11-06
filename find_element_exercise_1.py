import time
from selenium.webdriver.common.by import By
from selenium import webdriver

driver = webdriver.Edge()

driver.get("https://around-v1.nm.tripleten-services.com/signin?lng=en")
time.sleep(5)

title_element = driver.find_element(By.CSS_SELECTOR, ".auth-form__title")
print("Login form title:", title_element.text)

driver.quit()
