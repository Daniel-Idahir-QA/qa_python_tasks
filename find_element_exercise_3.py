import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Edge()

driver.get("https://around-v1.nm.tripleten-services.com/signin?lng=en")
time.sleep(5)

email = driver.find_element(By.ID, "email")
password = driver.find_element(By.ID, "password")

assert email.get_attribute("placeholder") == "Email", f"Expected 'Correo electrónico', but got '{email.get_attribute('placeholder')}'"
assert password.get_attribute("placeholder") == "Password", f"Expected 'Contraseña', but got '{password.get_attribute('placeholder')}'"
print("Pruebas exitosas!")


driver.quit()