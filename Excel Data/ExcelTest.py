from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import pandas as pd
import time

# ✅ Chrome options
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
chrome_options.add_experimental_option("prefs", {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False
})
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])

driver = webdriver.Chrome(options=chrome_options)
wait = WebDriverWait(driver, 10)

data = pd.read_excel("facebook_test_data.xlsx")
data.columns = data.columns.str.strip()
data['Status'] = data['Status'].astype(str)

for index, row in data.iterrows():
    print(f"\nRunning Test Case {index + 1}")

    email    = str(row['Email']).strip()
    password = str(row['Password']).strip()
    expected = str(row['ExpectedResult']).strip().lower()

    driver.get("https://www.facebook.com")
    time.sleep(3)

    # ✅ Dismiss any popup
    try:
        alert = driver.switch_to.alert
        alert.accept()
    except:
        pass

    try:
        email_field = wait.until(EC.element_to_be_clickable((By.NAME, "email")))
        email_field.clear()
        email_field.send_keys(email)

        pass_field = wait.until(EC.element_to_be_clickable((By.NAME, "pass")))
        pass_field.clear()
        pass_field.send_keys(password)
        pass_field.send_keys(Keys.RETURN)

        time.sleep(5)

        # ✅ Dismiss popup after login attempt
        try:
            alert = driver.switch_to.alert
            alert.accept()
        except:
            pass

        current_url = driver.current_url
        login_success = "login" not in current_url and "facebook.com" in current_url

        # ✅ Check for error message on page
        try:
            error_elements = driver.find_elements(By.XPATH,
                '//*[contains(@id,"error") or contains(@data-testid,"royal_login_error") or contains(@class,"error")]'
            )
            for el in error_elements:
                if el.is_displayed() and el.text.strip() != "":
                    login_success = False
                    print(f"   ⚠️ Error: {el.text.strip()}")
                    break
        except:
            pass

        actual = "success" if login_success else "fail"

        if actual == expected:
            data.at[index, 'Status'] = 'PASS'
            print(f"✅ PASS — Expected: {expected} | Actual: {actual}")
        else:
            data.at[index, 'Status'] = 'FAIL'
            print(f"❌ FAIL — Expected: {expected} | Actual: {actual}")

    except Exception as e:
        data.at[index, 'Status'] = f'ERROR: {str(e)}'
        print(f"⚠️ ERROR for {email}: {e}")

data.to_excel("facebook_test_data.xlsx", index=False)
print("\n✅ Done! Status column updated in Excel.")

input("\nPress Enter to close browser...")
driver.quit()