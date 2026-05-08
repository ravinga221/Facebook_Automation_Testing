from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

# ✅ Open Chrome fullscreen, disable password popup
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False
})

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)
wait = WebDriverWait(driver, 15)

driver.get("https://www.facebook.com")
time.sleep(3)

# Fill email
email = wait.until(EC.element_to_be_clickable((By.NAME, "email")))
email.send_keys("deshaniravinga1@gmail.com")
time.sleep(1)

# Fill password
password = wait.until(EC.element_to_be_clickable((By.NAME, "pass")))
password.send_keys("Maththi@123")
time.sleep(1)

# ✅ Press Enter — most reliable way to login
password.send_keys(Keys.RETURN)
time.sleep(5)

print("✅ Login attempted!")
input("Press Enter to close browser...")
driver.quit()



