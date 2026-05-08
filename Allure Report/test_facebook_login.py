import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time


@allure.title("Facebook Login Automation Test")
@allure.description("Test Facebook login functionality using Selenium")

def test_facebook_login():

    # Open Chrome fullscreen
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")

    chrome_options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False
    })

    # Setup driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)

    wait = WebDriverWait(driver, 15)
 
    # Open Facebook
    driver.get("https://www.facebook.com")
    time.sleep(3)

    # Fill email
    email = wait.until(
        EC.element_to_be_clickable((By.NAME, "email"))
    )
    email.send_keys("deshaniravinga1@gmail.com")
    time.sleep(1)

    # Fill password
    password = wait.until(
        EC.element_to_be_clickable((By.NAME, "pass"))
    )
    password.send_keys("Maththi@123")
    time.sleep(1)

    # Press Enter to login
    password.send_keys(Keys.RETURN)
    time.sleep(5)

    # Screenshot
    driver.save_screenshot("facebook_login.png")

    # Attach screenshot to Allure report
    allure.attach.file(
        "facebook_login.png",
        name="Facebook Login Screenshot",
        attachment_type=allure.attachment_type.PNG
    )

    print("✅ Login attempted!")

    driver.quit()