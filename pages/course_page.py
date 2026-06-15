from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

BASE_URL = "https://school.moodledemo.net"

class CoursePage:

    COURSE_LIST   = (By.CSS_SELECTOR,
        ".coursebox, .dashboard-card")
    COURSE_LINK   = (By.CSS_SELECTOR,
        ".coursename a, .dashboard-card-title a")
    SECTIONS      = (By.CSS_SELECTOR,
        ".section, li.section")
    CONTENT_ITEMS = (By.CSS_SELECTOR,
        ".activity, .modtype_resource, "
        ".modtype_page")
    VIDEO_ITEMS   = (By.CSS_SELECTOR,
        ".mediaplugin, video")
    IFRAME        = (By.CSS_SELECTOR,
        "iframe")

    def __init__(self, driver):
        self.driver = driver
        self.wait   = WebDriverWait(driver, 15)

    def open_courses(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Opening All Courses Page")
        print("="*50)
        # Try enrolled courses first
        self.driver.get(BASE_URL + "/my/courses.php")
        self.wait.until(lambda d: d.execute_script(
            "return document.readyState") == "complete")
        time.sleep(8)
        self.driver.execute_script(
            "window.scrollTo(0, 400);")
        time.sleep(3)

        # If no enrolled courses found switch to catalog
        quick_check = self.driver.find_elements(
            By.CSS_SELECTOR,
            ".coursebox, .dashboard-card, .coursename")
        if len(quick_check) == 0:
            print("⚠️ No enrolled courses — trying catalog...")
            self.driver.get(
                BASE_URL + "/course/index.php")
            time.sleep(8)
            self.driver.execute_script(
                "window.scrollTo(0, 400);")
            time.sleep(3)

        print("✅ Courses page loaded!")
        print(f"   URL: {self.driver.current_url}")
        time.sleep(10)
    def get_all_courses(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Getting All Available Courses")
        print("="*50)
        try:
            # Wait for page to fully render
            self.wait.until(lambda d: d.execute_script(
                "return document.readyState") == "complete")
            time.sleep(8)

            # Scroll down to trigger lazy load
            self.driver.execute_script(
                "window.scrollBy(0, 500);")
            time.sleep(3)

            # Try selectors one by one
            all_selectors = [
                ".coursebox",
                ".course-info-container",
                ".coursename",
                ".course-listitem",
                "[data-region='course-content']",
                ".card.dashboard-card",
                "h3.coursename",
                ".courses .course",
            ]
            courses = []
            for sel in all_selectors:
                found = self.driver.find_elements(
                    By.CSS_SELECTOR, sel)
                if len(found) > 0:
                    courses = found
                    print(f"✅ Found with: {sel}")
                    break

            # If still 0 — check page source for debug
            if len(courses) == 0:
                src = self.driver.page_source
                if "coursebox" in src:
                    print("⚠️ Courses in page but selector missed!")
                elif "No courses" in src:
                    print("⚠️ No courses enrolled!")
                else:
                    print("⚠️ Page may not have loaded!")

            print(f"✅ Total courses found: {len(courses)}")
            time.sleep(10)
            return courses
        except Exception as e:
            print(f"❌ Error: {e}")
            return []
    def click_first_course(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Opening First Course")
        print("="*50)
        try:
            # Try multiple link selectors
            selectors = [
                ".coursename a",
                ".course-info-container a",
                ".coursebox a.aalink",
                "h3.coursename a",
                ".coursebox .coursename a",
                "a.aalink"
            ]
            link = None
            for sel in selectors:
                links = self.driver.find_elements(
                    By.CSS_SELECTOR, sel)
                if links:
                    link = links[0]
                    print(f"✅ Link found: {sel}")
                    print(f"   Text: {link.text}")
                    break
            if link:
                self.driver.execute_script(
                    "arguments[0].click();", link)
                time.sleep(10)
                print(f"✅ Course opened!")
                print(f"   URL: {self.driver.current_url}")
                time.sleep(10)
            else:
                print("❌ No course links found!")
        except Exception as e:
            print(f"❌ Course open error: {e}")

    def get_course_sections(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Checking Course Sections")
        print("="*50)
        try:
            sections = self.driver.find_elements(
                *self.SECTIONS)
            print(f"✅ Sections found: {len(sections)}")
            time.sleep(10)  # ⏳ See sections
            return len(sections)
        except:
            print("❌ No sections found!")
            return 0

    def get_content_items(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Checking Content Delivery")
        print("="*50)
        try:
            items = self.driver.find_elements(
                *self.CONTENT_ITEMS)
            print(f"✅ Content items found: {len(items)}")
            time.sleep(10)  # ⏳ See content
            return len(items)
        except:
            print("❌ No content found!")
            return 0

    def check_iframe_content(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Checking iFrame Content")
        print("="*50)
        try:
            iframes = self.driver.find_elements(
                *self.IFRAME)
            if iframes:
                self.driver.switch_to.frame(
                    iframes[0])
                print("✅ Switched into iFrame!")
                time.sleep(10)  # ⏳ See iframe
                self.driver.switch_to.default_content()
                print("✅ Switched back from iFrame!")
                time.sleep(10)  # ⏳ See page again
                return True
            print("⚠️ No iFrames found on page!")
            time.sleep(10)
            return False
        except Exception as e:
            print(f"❌ iFrame error: {e}")
            return False

    def check_multimedia(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Checking Multimedia Content")
        print("="*50)
        try:
            videos = self.driver.find_elements(
                *self.VIDEO_ITEMS)
            print(f"✅ Media items found: {len(videos)}")
            time.sleep(10)  # ⏳ See media
            return len(videos)
        except:
            print("❌ No media found!")
            return 0

    def is_course_page_loaded(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Verifying Course Page Loaded")
        print("="*50)
        try:
            self.wait.until(
                EC.url_contains("course"))
            print("✅ Course page loaded!")
            print(f"   URL: {self.driver.current_url}")
            time.sleep(10)  # ⏳ See course page
            return True
        except:
            print("❌ Course page not loaded!")
            return False

    def get_current_url(self):
        return self.driver.current_url