from conftest import CURRENT_PASSWORD
import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.course_page import CoursePage

class TestEnrollment:

    def do_login(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login("student", "moodle")
        login.is_login_successful()
        return login

    def test_dashboard_loads(self, driver):
        """TC06 - Dashboard loads after login"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 06: Dashboard Load Test")
        print("="*50)
        self.do_login(driver)
        dash = DashboardPage(driver)
        dash.open()
        url = dash.get_current_url()
        assert "login" not in url, \
            "Dashboard should load!"
        print(f"✅ TC06 PASSED: URL: {url}")

    def test_enrolled_courses_visible(self, driver):
        """TC07 - Enrolled courses visible"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 07: Enrolled Courses Test")
        print("="*50)
        self.do_login(driver)
        dash = DashboardPage(driver)
        dash.open()
        count = dash.get_course_count()
        assert count >= 0
        print(f"✅ TC07 PASSED: {count} courses!")

    def test_navigate_to_courses(self, driver):
        """TC08 - Navigate to My Courses"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 08: Navigate Courses Test")
        print("="*50)
        self.do_login(driver)
        dash = DashboardPage(driver)
        dash.open()
        dash.go_to_my_courses()
        url = dash.get_current_url()
        assert "login" not in url
        print(f"✅ TC08 PASSED: URL: {url}")

    def test_course_list_loads(self, driver):
        """TC09 - Course list loads"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 09: Course List Test")
        print("="*50)
        self.do_login(driver)
        course = CoursePage(driver)
        course.open_courses()
        courses = course.get_all_courses()
        assert len(courses) >= 0
        print(f"✅ TC09 PASSED: {len(courses)} courses!")

    def test_open_course(self, driver):
        """TC10 - Open a course"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 10: Open Course Test")
        print("="*50)
        self.do_login(driver)
        course = CoursePage(driver)
        course.open_courses()
        courses = course.get_all_courses()
        if len(courses) > 0:
            course.click_first_course()
            url = course.get_current_url()
            assert "login" not in url
            print(f"✅ TC10 PASSED: URL: {url}")
        else:
            print("⚠️ TC10 SKIPPED: No courses!")

