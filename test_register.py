from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

# Step 1: Set up the path to your register.html file
file_path = "file://" + os.path.abspath("register.html")

# Step 2: Launch the browser
driver = webdriver.Chrome()

try:
    # Step 3: Open the register.html file
    driver.get(file_path)
    time.sleep(1)  # wait for page to load

    # Step 4: Check if the form is present
    form = driver.find_element(By.TAG_NAME, "form")
    print("Form found:", form is not None)

    # Step 5: Find input fields by 'name' attribute
    username = driver.find_element(By.NAME, "username")
    email = driver.find_element(By.NAME, "email")
    password = driver.find_element(By.NAME, "password")
    submit_button = driver.find_element(By.TAG_NAME, "button")

    print("Username field found:", username is not None)
    print("Email field found:", email is not None)
    print("Password field found:", password is not None)
    print("Submit button found:", submit_button is not None)

    # Step 6: Fill the form
    username.send_keys("testuser")
    email.send_keys("test@example.com")
    password.send_keys("securepass")

    print("Form fields filled.")

    # Step 7: Click the submit button
    submit_button.click()
    print("Form submitted.")

    # Wait to see the result
    time.sleep(3)

finally:
    # Step 8: Close the browser
    driver.quit()
