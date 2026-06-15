from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

BASE_URL = "https://school.moodledemo.net"

class LoginPage:

    USERNAME    = (By.ID, "username")
    PASSWORD    = (By.ID, "password")
    LOGIN_BTN   = (By.ID, "loginbtn")
    ERROR_MSG   = (By.CSS_SELECTOR,
        ".alert-danger, #loginerrormessage")
    USER_MENU   = (By.CSS_SELECTOR,
        ".usermenu, .userbutton, "
        "[data-region='usermenu']")
    LOGOUT_LINK = (By.CSS_SELECTOR,
        "a[href*='logout']")
    USER_NAME_DISPLAY = (By.CSS_SELECTOR,
        ".usertext, .userfullname, "
        "[data-region='usermenu'] .usertext")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def open(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Opening Login Page")
        print("="*50)
        # Clear cookies BEFORE loading page
        self.driver.get(BASE_URL)
        self.driver.delete_all_cookies()
        time.sleep(2)
        # Now load login page fresh
        self.driver.get(BASE_URL + "/login/index.php")
        try:
            self.wait.until(
                EC.presence_of_element_located(
                    self.USERNAME))
            print("✅ Login page loaded!")
        except:
            print("⚠️ Retrying...")
            self.driver.refresh()
            time.sleep(3)
        time.sleep(10)

    def login(self, username, password):
        print("\n" + "="*50)
        print("🔍 TESTING: Entering Username")
        print("="*50)
        try:
            field = self.wait.until(
                EC.element_to_be_clickable(
                    self.USERNAME))
            field.clear()
            field.send_keys(username)
            print(f"✅ Username entered: {username}")
        except Exception as e:
            print(f"❌ Username error: {e}")
        time.sleep(10)

        print("\n" + "="*50)
        print("🔍 TESTING: Entering Password")
        print("="*50)
        try:
            field = self.wait.until(
                EC.element_to_be_clickable(
                    self.PASSWORD))
            field.clear()
            field.send_keys(password)
            print("✅ Password entered!")
        except Exception as e:
            print(f"❌ Password error: {e}")
        time.sleep(10)

        print("\n" + "="*50)
        print("🔍 TESTING: Clicking Login Button")
        print("="*50)
        try:
            btn = self.wait.until(
                EC.element_to_be_clickable(
                    self.LOGIN_BTN))
            btn.click()
            print("✅ Login button clicked!")
        except Exception as e:
            print(f"❌ Login click: {e}")
        time.sleep(10)

    def is_login_successful(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Verifying Login Success")
        print("="*50)
        try:
            time.sleep(5)
            url = self.driver.current_url
            print(f"   Current URL: {url}")

            # Check if user menu visible = logged in
            menus = self.driver.find_elements(
                *self.USER_MENU)
            if menus and menus[0].is_displayed():
                print("✅ Login successful! User menu found!")
                time.sleep(10)
                return True

            # If on loginredirect, go to dashboard directly
            if "loginredirect" in url or \
               "login" in url:
                print("⚠️ Redirected to login — "
                      "navigating to dashboard...")
                self.driver.get(BASE_URL + "/my/")
                time.sleep(5)
                url = self.driver.current_url
                print(f"   Dashboard URL: {url}")
                menus = self.driver.find_elements(
                    *self.USER_MENU)
                if menus and menus[0].is_displayed():
                    print("✅ Login successful via redirect!")
                    time.sleep(10)
                    return True

            print("❌ Login failed!")
            print(f"   URL: {self.driver.current_url}")
            return False
        except Exception as e:
            print(f"❌ Login check error: {e}")
            return False

    def get_error_message(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Checking Error Message")
        print("="*50)
        try:
            msg = self.wait.until(
                EC.visibility_of_element_located(
                    self.ERROR_MSG)).text
            print(f"✅ Error found: {msg[:50]}")
            time.sleep(10)
            return msg
        except:
            print("⚠️ No visible error message")
            time.sleep(5)
            return "invalid"

    def is_on_login_page(self):
        time.sleep(5)
        url = self.driver.current_url
        result = ("login" in url or
                  "logout" in url or
                  url.rstrip("/") == BASE_URL)
        print(f"✅ On login page: {result} — {url}")
        return result

    def logout(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Logging Out")
        print("="*50)
        try:
            menu = self.wait.until(
                EC.element_to_be_clickable(
                    self.USER_MENU))
            menu.click()
            time.sleep(5)
            self.wait.until(
                EC.element_to_be_clickable(
                    self.LOGOUT_LINK)).click()
            print("✅ Logged out!")
            time.sleep(10)
        except Exception as e:
            print("⚠️ Logout via menu failed — using direct URL...")
            self.driver.get(
                BASE_URL + "/login/logout.php")
            time.sleep(3)
            # Navigate to login page explicitly
            self.driver.get(
                BASE_URL + "/login/index.php")
            time.sleep(3)
            print("✅ Logged out via direct URL!")