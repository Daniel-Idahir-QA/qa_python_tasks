import time
import random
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

# Add an explicit wait for the page to load
WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.CLASS_NAME, "profile__image")))

# Save the title of the most recent card
title_before = driver.find_element(By.CLASS_NAME, "card__title").text
time.sleep(2)

# Click on the button that posts a new card
new_post_click = driver.find_element(By.CLASS_NAME, "profile__add-button").click()
time.sleep(2)

# Generate the new name of the place and enter it in the Name field
titles = ["Tokio", "Berlin", "London", "Paris", "Seoul"]
random_title = random.choice(titles)
new_title = driver.find_element(By.ID, "place-name")
new_title.send_keys(random_title)
time.sleep(2)

# Insert link to the picture in the Link field
link_picture = driver.find_element(By.ID, "place-link").send_keys("https://practicum-content.s3.us-west-1.amazonaws.com/new-markets/qa-sprint-7/photoSelenium.jpg")
time.sleep(2)

# Save the data
save_new_post = WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, ".//form[@name='new-card']/button[text()='Save']"))).click()
time.sleep(2)

# Wait for the Delete button to appear
WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located((By.XPATH, "//li[@class='places__item card'][1]/button[@class='card__delete-button card__delete-button_visible']")))

# Check that the card has the correct title
title_after = driver.find_element(By.XPATH, "//li[@class='places__item card']//h2[@class='card__title']")
assert title_after.text == random_title, f"Se esperaba '{random_title}', pero se obtuvo '{title_after.text}'"

# Save the number of cards before deleting
cards_before = len(driver.find_elements(By.XPATH, "//li[@class='places__item card']"))
time.sleep(2)

# Delete the card
delete_cards = driver.find_element(By.XPATH,"//li[@class='places__item card'][1]/button[@class='card__delete-button card__delete-button_visible']").click()
time.sleep(2)

# Wait for the title of the most recent card to become equal to title_before
WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element((By.XPATH, "//li[@class='places__item card']//h2[@class='card__title']"), title_before))
time.sleep(2)

# Check that there is one less card now 
cards_after = len(driver.find_elements(By.XPATH, "//li[@class='places__item card']"))
assert cards_before - cards_after == 1
print(f"{cards_before} / {cards_after}")
time.sleep(2)

driver.quit()
