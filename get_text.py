import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Edge()
wait = WebDriverWait(driver, 10)
driver.get("https://around-v1.nm.tripleten-services.com/signin?lng=en")

time.sleep(3)

# Find the Email field and fill it in
wait.until(expected_conditions.presence_of_element_located((By.ID, "email"))).send_keys("dimonroyv@izzi.mx")

# Find the Password field and fill it in
wait.until(expected_conditions.presence_of_element_located((By.ID, "password"))).send_keys("dimonroyv")

# Find the Login button and click on it
wait.until(expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, ".auth-form__button"))).click()

wait.until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "header__user"
                                                                             "")))

logout_text = wait.until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "header__logout"))).text
# FInd the button, retrieve its text, and check that the text value is 'Logout'
assert logout_text.strip() in ['Cerrar sesión', 'Log out'], f"Se esperaba 'Cerrar sesión', pero se obtuvo '{logout_text}'"

driver.quit()

