import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.title("Facebook Forgot Password Redirect Test")
@allure.description("Verifies that clicking 'Forgot password?' redirects to the password recovery page")
@allure.severity(allure.severity_level.CRITICAL)
def test_forgot_password_redirect(driver):

    with allure.step("Open Facebook homepage"):
        driver.get("https://www.facebook.com")

    wait = WebDriverWait(driver, 15)

    with allure.step("Dismiss cookie popup if present"):
        try:
            cookie_btn = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.XPATH, 
                    "//button[contains(text(), 'Allow') or "
                    "contains(text(), 'Accept') or "
                    "contains(text(), 'OK')]"
                ))
            )
            cookie_btn.click()
        except:
            pass  # No popup appeared, continue normally

    with allure.step("Click 'Forgot password?' link"):
        forgot_link = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(@href, 'recover')]")  # ✅ href-based, more stable
            )
        )
        forgot_link.click()

    with allure.step("Wait for redirect to recovery page"):
        wait.until(EC.url_contains("recover"))

    with allure.step("Take screenshot of recovery page"):
        screenshot = driver.get_screenshot_as_png()
        allure.attach(
            screenshot,
            name="Recovery Page Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    with allure.step("Validate URL contains 'recover'"):
        current_url = driver.current_url
        allure.attach(
            current_url,
            name="Current URL",
            attachment_type=allure.attachment_type.TEXT
        )
        assert "recover" in current_url, f"Expected 'recover' in URL but got: {current_url}"