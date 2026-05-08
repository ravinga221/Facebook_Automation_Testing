from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

# ✅ Chrome setup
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

# ✅ Click "Create new account"
print("🔍 Clicking Create new account...")
try:
    btn = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Create new account")))
    btn.click()
except:
    try:
        btn = driver.find_element(By.XPATH, "//a[contains(text(),'Create new account')]")
        driver.execute_script("arguments[0].click();", btn)
    except:
        btn = driver.find_element(By.XPATH, "//*[@data-testid='open-registration-form-button']")
        driver.execute_script("arguments[0].click();", btn)

time.sleep(4)
print("✅ Modal should be open now.\n")

# ✅ Print ALL input fields found on the page
print("=" * 60)
print("📋 ALL INPUT FIELDS FOUND IN THE FORM:")
print("=" * 60)

all_inputs = driver.find_elements(By.TAG_NAME, "input")
for i, inp in enumerate(all_inputs):
    name        = inp.get_attribute("name")
    input_id    = inp.get_attribute("id")
    placeholder = inp.get_attribute("placeholder")
    input_type  = inp.get_attribute("type")
    aria_label  = inp.get_attribute("aria-label")
    print(f"[{i}] type={input_type} | name={name} | id={input_id} | placeholder={placeholder} | aria-label={aria_label}")

print("=" * 60)

# ✅ Print ALL select (dropdown) fields
print("\n📋 ALL DROPDOWN (SELECT) FIELDS FOUND:")
print("=" * 60)
all_selects = driver.find_elements(By.TAG_NAME, "select")
for i, sel in enumerate(all_selects):
    name     = sel.get_attribute("name")
    sel_id   = sel.get_attribute("id")
    print(f"[{i}] name={name} | id={sel_id}")

print("=" * 60)
print("\n✅ Copy the output above and send it — we will fix the locators!")
input("\nPress Enter to close browser...")
driver.quit()