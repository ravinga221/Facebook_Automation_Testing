from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://www.facebook.com")

wait = WebDriverWait(driver, 20)

# Wait and type email (use NAME instead of ID)
email = wait.until(EC.element_to_be_clickable((By.NAME, "email")))
email.click()
email.clear()
email.send_keys("0123456789")

# Wait and type password
password = wait.until(EC.element_to_be_clickable((By.NAME, "pass")))
password.click()
password.clear()
password.send_keys("wrong")

print("Typing done...")

input("Check... Press Enter")

driver.quit()

