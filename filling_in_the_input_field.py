import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

driver = webdriver.Edge()
driver.get("https://around-v1.nm.tripleten-services.com/signin?lng=en")
time.sleep(5)

# Find the Email field and fill it in
email = driver.find_element(By.ID, "email").send_keys("email_example@gmail.com")
time.sleep(2)

# Find the Password field and fill it in
password = driver.find_element(By.ID, "password").send_keys("Password")
time.sleep(2)

# Find the Login button and click on it
button_login = driver.find_element(By.CLASS_NAME, "auth-form__button").click()
time.sleep(5)

# Add an explicit wait for the page to load
WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "header__user")))

# Check that the current URL is 'https://around-v1.nm.tripleten-services.com/signin?lng=en'
current_url = driver.current_url
print(f"Current url: {current_url}")

driver.quit()
