import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

webdriver = webdriver.Edge()
webdriver.get("https://google.com")
time.sleep(5)

webdriver.find_element(By.TAG_NAME, "textarea").send_keys("Gatos")
time.sleep(5)
webdriver.find_element(By.TAG_NAME, "textarea").clear()
time.sleep(3)
webdriver.find_element(By.TAG_NAME, "textarea").send_keys("Perros").en
time.sleep(5)