from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# Setup
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://www.facebook.com")

wait = WebDriverWait(driver, 15)

# Click "Forgot Password?"
forgot_link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Forgot password?")))
forgot_link.click()

# Wait for new page
wait.until(EC.url_contains("recover"))

# Validation
if "recover" in driver.current_url:
    print("Redirected to Password Recovery Page")
else:
    print("Test Failed")

driver.quit()

