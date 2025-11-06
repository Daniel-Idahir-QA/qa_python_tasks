import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://around-v1.nm.tripleten-services.com/signin?lng=en")
time.sleep(3)
# Find the Email field and fill it in
email = driver.find_element(By.ID, "email").send_keys("dimonroyv@izzi.mx")

# Find the Password field and fill it in
password = driver.find_element(By.ID, "password").send_keys("dimonroyv")
time.sleep(3)
# Find the Login button and click on it
button_login = driver.find_element(By.CSS_SELECTOR, ".auth-form__button").click()
time.sleep(3)
# Add an explicit wait for the page to load
WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.CLASS_NAME, "card__image")))

# Find the footer
element = driver.find_element(By.TAG_NAME, "footer")

# Scroll the footer into view
driver.execute_script("arguments[0].scrollIntoView();", element)

# Check that the footer contains the string 'Around'
assert 'Around' in element.text

driver.quit()
