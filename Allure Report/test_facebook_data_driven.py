import pytest
import allure
import pandas as pd
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

from webdriver_manager.chrome import ChromeDriverManager


# Excel file path
EXCEL_PATH = r"C:\MY\SLT\Facebook Website Automation Test\Allure Report\facebook_test_data.xlsx"


# Read Excel data
def get_excel_data():

    df = pd.read_excel(EXCEL_PATH, dtype=str)

    # Clean column names
    df.columns = df.columns.str.strip().str.lower()

    # Remove empty rows
    df = df.dropna(subset=["email", "password", "expectedresult"])

    # Return all required columns
    return df[["email", "password", "expectedresult"]].values.tolist()


@allure.feature("Facebook Login Automation")
@allure.story("Data Driven Login Testing using Excel")

@pytest.mark.parametrize(
    "email, password, expected_result",
    get_excel_data()
)

def test_facebook_login(email, password, expected_result):

    # Dynamic title in Allure Report
    allure.dynamic.title(f"Facebook Login Test - {email}")

    chrome_options = Options()

    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")

    # Reduce automation detection
    chrome_options.add_argument(
        "--disable-blink-features=AutomationControlled"
    )

    chrome_options.add_experimental_option(
        "excludeSwitches",
        ["enable-automation"]
    )

    # Disable password popup
    chrome_options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False
        }
    )

    service = Service(ChromeDriverManager().install())

    driver = webdriver.Chrome(
        service=service,
        options=chrome_options
    )

    wait = WebDriverWait(driver, 20)

    try:

        with allure.step("Open Facebook Website"):

            driver.get("https://www.facebook.com")

            time.sleep(3)

        with allure.step(f"Entering Email: {email}"):

            email_field = wait.until(
                EC.element_to_be_clickable((By.NAME, "email"))
            )

            email_field.click()

            email_field.send_keys(Keys.CONTROL + "a")

            email_field.send_keys(Keys.BACKSPACE)

            email_field.send_keys(email)

        with allure.step("Entering Password"):

            pass_field = wait.until(
                EC.element_to_be_clickable((By.NAME, "pass"))
            )

            pass_field.click()

            pass_field.send_keys(Keys.CONTROL + "a")

            pass_field.send_keys(Keys.BACKSPACE)

            pass_field.send_keys(password)

        with allure.step("Click Login"):

            pass_field.send_keys(Keys.ENTER)

            time.sleep(8)

        with allure.step("Validate Login Result"):

            current_url = driver.current_url.lower()

            login_button_exists = (
                len(driver.find_elements(By.NAME, "login")) > 0
            )

            # Determine actual result
            if (
                login_button_exists
                or "login" in current_url
                or "recover" in current_url
                or "checkpoint" in current_url
            ):

                actual_result = "fail"

            else:

                actual_result = "success"

            # Screenshot for Allure
            screenshot_name = (
                f"{email.replace('@', '_')}.png"
            )

            driver.save_screenshot(screenshot_name)

            allure.attach.file(
                screenshot_name,
                name=f"Screenshot - {email}",
                attachment_type=allure.attachment_type.PNG
            )

            print(
                f"Expected: {expected_result.lower()} | "
                f"Actual: {actual_result}"
            )

            # Validation
            assert actual_result == expected_result.lower(), (
                f"Test Failed for {email} | "
                f"Expected: {expected_result} | "
                f"Actual: {actual_result}"
            )

            print(f"✅ Test Passed for {email}")

    finally:

        driver.quit()