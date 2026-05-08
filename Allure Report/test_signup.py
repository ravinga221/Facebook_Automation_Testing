import pytest
import allure
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains

from webdriver_manager.chrome import ChromeDriverManager


@allure.feature("Facebook Registration Automation")
@allure.story("Create New Facebook Account")

@allure.title("Facebook Create Account Test")

def test_facebook_registration():

    # Chrome setup
    chrome_options = Options()

    chrome_options.add_argument("--start-maximized")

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

    wait = WebDriverWait(driver, 15)

    actions = ActionChains(driver)

    try:

        with allure.step("Open Facebook Website"):

            driver.get("https://www.facebook.com")

            time.sleep(3)

        # -------------------------------------------------
        # Click Create New Account
        # -------------------------------------------------
        with allure.step("Click Create New Account"):

            try:

                btn = wait.until(
                    EC.element_to_be_clickable(
                        (By.LINK_TEXT, "Create new account")
                    )
                )

                btn.click()

            except:

                try:

                    btn = driver.find_element(
                        By.XPATH,
                        "//a[contains(text(),'Create new account')]"
                    )

                    driver.execute_script(
                        "arguments[0].click();",
                        btn
                    )

                except:

                    btn = driver.find_element(
                        By.XPATH,
                        "//*[@data-testid='open-registration-form-button']"
                    )

                    driver.execute_script(
                        "arguments[0].click();",
                        btn
                    )

            time.sleep(4)

        # -------------------------------------------------
        # Helper function
        # -------------------------------------------------
        def fill_field(element, value):

            driver.execute_script(
                "arguments[0].scrollIntoView(true);",
                element
            )

            time.sleep(0.3)

            driver.execute_script(
                "arguments[0].click();",
                element
            )

            time.sleep(0.3)

            element.clear()

            time.sleep(0.2)

            for char in value:

                element.send_keys(char)

                time.sleep(0.05)

            time.sleep(0.5)

        # -------------------------------------------------
        # Fill Registration Form
        # -------------------------------------------------
        with allure.step("Fill Registration Form"):

            inputs = wait.until(
                EC.presence_of_all_elements_located(
                    (By.TAG_NAME, "input")
                )
            )

            # First Name
            fill_field(inputs[0], "Nilan")

            # Last Name
            fill_field(inputs[1], "Sadakelum")

            # Email
            fill_field(
                inputs[2],
                "johndoe_test999@gmail.com"
            )

            inputs[0].click()

            time.sleep(2)

            inputs = driver.find_elements(
                By.TAG_NAME,
                "input"
            )

            # Email confirmation + password
            if len(inputs) > 4:

                fill_field(
                    inputs[3],
                    "johndoe_test999@gmail.com"
                )

                fill_field(
                    inputs[4],
                    "Test@1234"
                )

            else:

                fill_field(
                    inputs[3],
                    "Test@1234"
                )

        # -------------------------------------------------
        # Select Date of Birth
        # -------------------------------------------------
        with allure.step("Select Date of Birth"):

            # Day
            day_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//*[@aria-label='Select day']")
                )
            )

            driver.execute_script(
                "arguments[0].click();",
                day_btn
            )

            time.sleep(1)

            driver.execute_script(
                "arguments[0].click();",
                wait.until(
                    EC.element_to_be_clickable(
                        (
                            By.XPATH,
                            "//*[@role='option'][normalize-space()='15']"
                        )
                    )
                )
            )

            # Month
            month_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//*[@aria-label='Select month']")
                )
            )

            driver.execute_script(
                "arguments[0].click();",
                month_btn
            )

            time.sleep(1)

            driver.execute_script(
                "arguments[0].click();",
                wait.until(
                    EC.element_to_be_clickable(
                        (
                            By.XPATH,
                            "//*[@role='option'][normalize-space()='May']"
                        )
                    )
                )
            )

            # Year
            year_btn = wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, "//*[@aria-label='Select year']")
                )
            )

            driver.execute_script(
                "arguments[0].click();",
                year_btn
            )

            time.sleep(1)

            driver.execute_script(
                "arguments[0].click();",
                wait.until(
                    EC.element_to_be_clickable(
                        (
                            By.XPATH,
                            "//*[@role='option'][normalize-space()='1995']"
                        )
                    )
                )
            )

        # -------------------------------------------------
        # Select Gender
        # -------------------------------------------------
        with allure.step("Select Gender"):

            select_gender_btn = wait.until(
                EC.element_to_be_clickable(
                    (
                        By.XPATH,
                        "//*[contains(text(),'Select your gender') or contains(text(),'Select Gender') or @aria-label='Select your gender']"
                    )
                )
            )

            driver.execute_script(
                "arguments[0].scrollIntoView(true);",
                select_gender_btn
            )

            time.sleep(0.5)

            driver.execute_script(
                "arguments[0].click();",
                select_gender_btn
            )

            time.sleep(2)

            male_option = wait.until(
                EC.element_to_be_clickable(
                    (
                        By.XPATH,
                        "//*[@role='option'][normalize-space()='Male'] | "
                        "//*[normalize-space(text())='Male'][@role='option'] | "
                        "//div[@role='option'][contains(.,'Male')]"
                    )
                )
            )

            driver.execute_script(
                "arguments[0].click();",
                male_option
            )

        # -------------------------------------------------
        # Screenshot before submit
        # -------------------------------------------------
        with allure.step("Capture Screenshot"):

            driver.save_screenshot(
                "facebook_registration.png"
            )

            allure.attach.file(
                "facebook_registration.png",
                name="Facebook Registration Screenshot",
                attachment_type=allure.attachment_type.PNG
            )

        # -------------------------------------------------
        # Submit Form
        # -------------------------------------------------
        with allure.step("Submit Registration Form"):

            submit_btn = wait.until(
                EC.element_to_be_clickable(
                    (
                        By.XPATH,
                        "//*[normalize-space(text())='Submit']"
                    )
                )
            )

            driver.execute_script(
                "arguments[0].scrollIntoView(true);",
                submit_btn
            )

            time.sleep(0.5)

            driver.execute_script(
                "arguments[0].click();",
                submit_btn
            )

            time.sleep(5)

        print("✅ Facebook Registration Test Completed")

    finally:

        driver.quit()