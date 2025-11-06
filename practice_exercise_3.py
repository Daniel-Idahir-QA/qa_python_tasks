import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Edge()
driver.get("https://around-v1.nm.tripleten-services.com/signin?lng=en")
time.sleep(5)

# Log in
email = driver.find_element(By.ID, "email").send_keys("dimonroyv@izzi.mx")
time.sleep(2)
password = driver.find_element(By.ID, "password").send_keys("dimonroyv")
time.sleep(2)
button_login = driver.find_element(By.CLASS_NAME, "auth-form__button").click()
time.sleep(5)

# Add an explicit wait for the feed to load
WebDriverWait(driver, 7).until(expected_conditions.visibility_of_element_located((By.CSS_SELECTOR, ".places__list")))
time.sleep(5)

# Find the card and scroll it into view
firts_item = driver.find_element(By.CSS_SELECTOR, ".places__item")
driver.execute_script("arguments[0].scrollIntoView();", firts_item)
time.sleep(5)

driver.quit()
