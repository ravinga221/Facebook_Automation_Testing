from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://www.saucedemo.com")

wait = WebDriverWait(driver, 10)

# Enter username
wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys("standard_user")

# Enter password
driver.find_element(By.ID, "password").send_keys("secret_sauce")

# Click login
driver.find_element(By.ID, "login-button").click()

# Validate login
if "inventory" in driver.current_url:
    print("✅ Login Successful")
else:
    print("❌ Login Failed")


# Add product to cart
wait.until(EC.presence_of_element_located((By.ID, "add-to-cart-sauce-labs-backpack"))).click()

# Go to cart
driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

# Verify product in cart
cart_item = wait.until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_item_name")))

if cart_item.text == "Sauce Labs Backpack":
    print("✅ Product added to cart successfully")
else:
    print("❌ Cart test failed")

driver.save_screenshot("cart_test.png")

input("Press Enter to close")
driver.quit()