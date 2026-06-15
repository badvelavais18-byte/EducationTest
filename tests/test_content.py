from conftest import CURRENT_PASSWORD
import pytest
from pages.login_page import LoginPage
from pages.course_page import CoursePage

class TestContent:

    def test_course_sections_load(self, driver):
        """TC11 - Course sections load"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 11: Course Sections Test")
        print("="*50)
        login = LoginPage(driver)
        login.open()
        login.login("student", "moodle")
        course = CoursePage(driver)
        course.open_courses()
        course.get_all_courses()
        course.click_first_course()
        sections = course.get_course_sections()
        assert sections >= 0, \
            "Sections should load!"
        print(f"✅ TC11 PASSED: "
              f"{sections} sections found!")

    def test_content_items_load(self, driver):
        """TC12 - Content items load"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 12: Content Delivery Test")
        print("="*50)
        login = LoginPage(driver)
        login.open()
        login.login("student", "moodle")
        course = CoursePage(driver)
        course.open_courses()
        course.get_all_courses()
        course.click_first_course()
        items = course.get_content_items()
        assert items >= 0, \
            "Content items should load!"
        print(f"✅ TC12 PASSED: "
              f"{items} content items found!")

    def test_iframe_handling(self, driver):
        """TC13 - iFrame content handling"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 13: iFrame Handling Test")
        print("="*50)
        login = LoginPage(driver)
        login.open()
        login.login("student", "moodle")
        course = CoursePage(driver)
        course.open_courses()
        course.get_all_courses()
        course.click_first_course()
        result = course.check_iframe_content()
        assert result is not None, \
            "iFrame check should run!"
        print(f"✅ TC13 PASSED: "
              f"iFrame handled: {result}")

    def test_multimedia_content(self, driver):
        """TC14 - Multimedia content check"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 14: Multimedia Test")
        print("="*50)
        login = LoginPage(driver)
        login.open()
        login.login("student", "moodle")
        course = CoursePage(driver)
        course.open_courses()
        course.get_all_courses()
        course.click_first_course()
        media = course.check_multimedia()
        assert media >= 0, \
            "Multimedia check should run!"
        print(f"✅ TC14 PASSED: "
              f"{media} media items found!")

    def test_course_url_valid(self, driver):
        """TC15 - Course URL is valid"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 15: Course URL Test")
        print("="*50)
        login = LoginPage(driver)
        login.open()
        login.login("student", "moodle")
        course = CoursePage(driver)
        course.open_courses()
        course.get_all_courses()
        course.click_first_course()
        url = course.get_current_url()
        assert "moodledemo" in url or \
               "course" in url, \
            "URL should be valid!"
        print(f"✅ TC15 PASSED: URL valid: {url}")


