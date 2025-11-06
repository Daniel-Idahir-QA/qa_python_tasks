import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

driver = webdriver.Edge()
wait = WebDriverWait(driver, 10)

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
WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "profile__image")))

# Click on the profile picture
click_profile = driver.find_element(By.CLASS_NAME, "profile__image").click()
time.sleep(3)
# Insert the link to the picture in the Link field, using the avatar_url variable
avatar_url = "https://practicum-content.s3.us-west-1.amazonaws.com/new-markets/qa-sprint-7/avatarSelenium.png"
change_avatar_profile = driver.find_element(By.ID, "owner-avatar").send_keys(avatar_url)
time.sleep(3)
# Save the new picture
save_new_avatar = driver.find_element(By.XPATH, "//form[@name='edit-avatar']/button[text()='Save']").click()
time.sleep(3)
# Save the value of the style attribute for the profile picture element to the style variable
WebDriverWait(driver, 5).until(expected_conditions.text_to_be_present_in_element_attribute((By.CLASS_NAME, "profile__image"), 'style', avatar_url))
# Check that style contains the link to the profile picture
style = driver.find_element(By.CLASS_NAME, "profile__image").get_attribute("style")
assert "https://practicum-content.s3.us-west-1.amazonaws.com/new-markets/qa-sprint-7/avatarSelenium.png" in style, f"Valor real de style: {style}"
print (f"Valor real de style: {style}")
driver.quit()
