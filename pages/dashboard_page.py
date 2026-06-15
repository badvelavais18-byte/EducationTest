from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

BASE_URL = "https://school.moodledemo.net"

class DashboardPage:

    COURSE_CARDS    = (By.CSS_SELECTOR,
        ".dashboard-card, .coursebox")
    MY_COURSES_LINK = (By.CSS_SELECTOR,
        "a[href*='mycourses'], a[href*='my/courses']")
    PROGRESS_BAR    = (By.CSS_SELECTOR,
        ".progress-bar, .completion-info")
    NOTIF_BTN       = (By.CSS_SELECTOR,
        "[data-region='popover-region-container']"
        " button, .nav-link.popover-region-toggle")

    def __init__(self, driver):
        self.driver = driver
        self.wait   = WebDriverWait(driver, 30)

    def open(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Opening Student Dashboard")
        print("="*50)
        self.driver.get(BASE_URL + "/my/")
        self.driver.maximize_window()
        print("✅ Dashboard page loaded!")
        print(f"   URL: {self.driver.current_url}")
        time.sleep(10)  # ⏳ See dashboard

    def is_dashboard_loaded(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Verifying Dashboard Loaded")
        print("="*50)
        try:
            self.wait.until(lambda d:
                "login" not in d.current_url)
            print("✅ Dashboard loaded!")
            print(f"   URL: {self.driver.current_url}")
            time.sleep(10)  # ⏳ See dashboard
            return True
        except:
            print("❌ Dashboard not loaded!")
            return False

    def get_course_count(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Counting Enrolled Courses")
        print("="*50)
        try:
            cards = self.driver.find_elements(
                *self.COURSE_CARDS)
            print(f"✅ Courses found: {len(cards)}")
            time.sleep(10)  # ⏳ See course cards
            return len(cards)
        except:
            print("❌ No courses found!")
            return 0

    def go_to_my_courses(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Navigating to My Courses")
        print("="*50)
        try:
            self.wait.until(
                EC.element_to_be_clickable(
                    self.MY_COURSES_LINK)).click()
            print("✅ Navigated to My Courses!")
            print(f"   URL: {self.driver.current_url}")
            time.sleep(10)  # ⏳ See courses page
        except Exception as e:
            self.driver.get(
                BASE_URL + "/my/courses.php")
            print("✅ Direct navigation used!")
            print(f"   URL: {self.driver.current_url}")
            time.sleep(10)  # ⏳ See courses page

    def check_progress_bars(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Checking Progress Tracking")
        print("="*50)
        try:
            bars = self.driver.find_elements(
                *self.PROGRESS_BAR)
            print(f"✅ Progress bars: {len(bars)}")
            time.sleep(10)  # ⏳ See progress bars
            return len(bars)
        except:
            print("❌ No progress bars found!")
            return 0

    def open_notifications(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Opening Notifications")
        print("="*50)
        try:
            self.wait.until(
                EC.element_to_be_clickable(
                    self.NOTIF_BTN)).click()
            print("✅ Notifications opened!")
            time.sleep(10)  # ⏳ See notifications
            return True
        except Exception as e:
            print("⚠️ Notifications panel not accessible — skipping...")
            return False

    def get_current_url(self):
        return self.driver.current_url
    