from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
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
actions = ActionChains(driver)

driver.get("https://www.facebook.com")
time.sleep(3)

# ─────────────────────────────────────────────
# ✅ Click "Create new account"
# ─────────────────────────────────────────────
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
print("✅ Modal opened!")

# ─────────────────────────────────────────────
# ✅ Helper: type character by character
# ─────────────────────────────────────────────
def fill_field(element, value):
    driver.execute_script("arguments[0].scrollIntoView(true);", element)
    time.sleep(0.3)
    driver.execute_script("arguments[0].click();", element)
    time.sleep(0.3)
    element.clear()
    time.sleep(0.2)
    for char in value:
        element.send_keys(char)
        time.sleep(0.05)
    time.sleep(0.5)

# ─────────────────────────────────────────────
# ✅ Fill text fields by index
# ─────────────────────────────────────────────
inputs = wait.until(EC.presence_of_all_elements_located((By.TAG_NAME, "input")))

print("✏️  Filling First Name...")
fill_field(inputs[0], "Nilan")

print("✏️  Filling Last Name...")
fill_field(inputs[1], "Sadakelum")

print("✏️  Filling Email...")
fill_field(inputs[2], "johndoe_test999@gmail.com")

inputs[0].click()
time.sleep(2)

inputs = driver.find_elements(By.TAG_NAME, "input")
if len(inputs) > 4:
    print("✏️  Filling Email Confirmation...")
    fill_field(inputs[3], "johndoe_test999@gmail.com")
    print("✏️  Filling Password...")
    fill_field(inputs[4], "Test@1234")
else:
    print("✏️  Filling Password...")
    fill_field(inputs[3], "Test@1234")

time.sleep(1)

# ─────────────────────────────────────────────
# ✅ Date of Birth
# ─────────────────────────────────────────────
print("📅 Selecting Date of Birth...")

day_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@aria-label='Select day']")))
driver.execute_script("arguments[0].click();", day_btn)
time.sleep(1)
driver.execute_script("arguments[0].click();", wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@role='option'][normalize-space()='15']"))))
time.sleep(1)
print("✅ Day selected: 15")

month_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@aria-label='Select month']")))
driver.execute_script("arguments[0].click();", month_btn)
time.sleep(1)
driver.execute_script("arguments[0].click();", wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@role='option'][normalize-space()='May']"))))
time.sleep(1)
print("✅ Month selected: May")

year_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@aria-label='Select year']")))
driver.execute_script("arguments[0].click();", year_btn)
time.sleep(1)
driver.execute_script("arguments[0].click();", wait.until(EC.element_to_be_clickable((By.XPATH, "//*[@role='option'][normalize-space()='1995']"))))
time.sleep(1)
print("✅ Year selected: 1995")

# ─────────────────────────────────────────────
# ✅ Gender — Step 1: click "Select your gender"
#             Step 2: pick "Male" from dropdown
# ─────────────────────────────────────────────
print("🔘 Selecting Gender...")

# Step 1 — click the "Select your gender" dropdown trigger
select_gender_btn = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//*[contains(text(),'Select your gender') or contains(text(),'Select Gender') or @aria-label='Select your gender']")
))
driver.execute_script("arguments[0].scrollIntoView(true);", select_gender_btn)
time.sleep(0.5)
driver.execute_script("arguments[0].click();", select_gender_btn)
time.sleep(2)
print("   ✅ Gender dropdown opened!")

# Step 2 — pick "Male" from the options that appear
try:
    male_option = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//*[@role='option'][normalize-space()='Male'] | "
                   "//*[normalize-space(text())='Male'][@role='option'] | "
                   "//div[@role='option'][contains(.,'Male')]")
    ))
    driver.execute_script("arguments[0].click();", male_option)
    print("✅ Gender selected: Male")
except Exception as e:
    print(f"⚠️  Could not find Male option — printing all options visible:")
    options = driver.find_elements(By.XPATH, "//*[@role='option']")
    for o in options:
        print(f"   option text='{o.text}'")

time.sleep(1)

# ─────────────────────────────────────────────
# ✅ Submit
# ─────────────────────────────────────────────
print("🚀 Submitting form...")
try:
    submit_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//*[normalize-space(text())='Submit']")
    ))
    driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
    time.sleep(0.5)
    driver.execute_script("arguments[0].click();", submit_btn)
    print("✅ Form submitted!")
except Exception as e:
    print(f"⚠️  Submit failed: {e}")

time.sleep(5)
input("Press Enter to close browser...")
driver.quit()