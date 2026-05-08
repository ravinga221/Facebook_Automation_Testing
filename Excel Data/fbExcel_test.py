from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import pandas as pd
import time

# Open Chrome fullscreen, no password popup
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False
})

driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 15)  # increased wait time

data = pd.read_excel("facebook_test_data.xlsx")
data.columns = data.columns.str.strip()
data['Status'] = data['Status'].astype(str)

for index, row in data.iterrows():
    print(f"\nRunning Test Case {index + 1}")

    email    = str(row['Email']).strip()
    password = str(row['Password']).strip()

    driver.get("https://www.facebook.com")
    time.sleep(5)   # wait for Facebook to fully load

    try:
        email_field = wait.until(EC.element_to_be_clickable((By.NAME, "email")))
        email_field.clear()
        email_field.send_keys(email)
        time.sleep(1)   # small pause after typing email

        pass_field = wait.until(EC.element_to_be_clickable((By.NAME, "pass")))
        pass_field.clear()
        pass_field.send_keys(password)
        time.sleep(1)   # small pause after typing password

        pass_field.send_keys(Keys.RETURN)

        time.sleep(6)   # wait for login redirect to complete

        # Wait until page fully loaded
        wait.until(lambda d: d.execute_script("return document.readyState") == "complete")

        if "facebook.com" in driver.current_url and "login" not in driver.current_url:
            print(f"✅ Login SUCCESS for: {email}")
            data.at[index, 'Status'] = 'PASS'
        else:
            print(f"❌ Login FAILED for: {email}")
            data.at[index, 'Status'] = 'FAIL'

    except Exception as e:
        print(f"⚠️ Error for {email}: {e}")
        data.at[index, 'Status'] = f'ERROR: {e}'

data.to_excel("facebook_test_data.xlsx", index=False)
print("\n✅ Results saved to Excel!")

input("\nPress Enter to close browser...")  # keeps browser open so you can see result
driver.quit()



