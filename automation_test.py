from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

# Positive Test Case
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

assert "inventory.html" in driver.current_url, "Login failed with valid credentials"

# Negative Test Case
driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID, "user-name").send_keys("invalid_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

error_msg = driver.find_element(By.CLASS_NAME, "error-message-container").text
assert "Username and password do not match" in error_msg

driver.quit()
