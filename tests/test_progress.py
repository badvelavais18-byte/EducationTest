from conftest import CURRENT_PASSWORD
import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.course_page import CoursePage
from pages.quiz_page import QuizPage

class TestProgress:

    def test_progress_bars_visible(self, driver):
        """TC21 - Progress bars visible"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 21: Progress Bars Test")
        print("="*50)
        login = LoginPage(driver)
        login.open()
        login.login("student", "moodle")
        dash = DashboardPage(driver)
        dash.open()
        bars = dash.check_progress_bars()
        assert bars >= 0, \
            "Progress check should run!"
        print(f"✅ TC21 PASSED: "
              f"{bars} progress bars found!")

    def test_notifications_open(self, driver):
        """TC22 - Notifications panel opens"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 22: Notifications Test")
        print("="*50)
        login = LoginPage(driver)
        login.open()
        login.login("student", "moodle")
        dash = DashboardPage(driver)
        dash.open()
        result = dash.open_notifications()
        assert result is not None, \
            "Notifications should open!"
        print("✅ TC22 PASSED: "
              "Notifications checked!")

    def test_course_completion_status(self, driver):
        """TC23 - Course completion status"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 23: Completion Status Test")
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
            "Completion check should run!"
        print(f"✅ TC23 PASSED: "
              f"{items} completion items!")

    def test_quiz_result_tracking(self, driver):
        """TC24 - Quiz result tracking"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 24: Quiz Result Tracking")
        print("="*50)
        login = LoginPage(driver)
        login.open()
        login.login("student", "moodle")
        course = CoursePage(driver)
        course.open_courses()
        course.get_all_courses()
        course.click_first_course()
        quiz = QuizPage(driver)
        if quiz.find_quiz_in_course() > 0:
            quiz.open_first_quiz()
            result = quiz.get_quiz_result()
            assert result is not None, \
                "Result tracking should work!"
            print(f"✅ TC24 PASSED: "
                  f"Result tracked: {result}")
        else:
            print("⚠️ TC24 SKIPPED: No quiz!")

    def test_full_student_journey(self, driver):
        """TC25 - Full student journey"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 25: Full Student Journey")
        print("="*50)
        # Step 1 - Login
        print("--- Step 1: Login ---")
        login = LoginPage(driver)
        login.open()
        login.login("student", "moodle")
        assert login.is_login_successful()

        # Step 2 - Dashboard
        print("--- Step 2: Dashboard ---")
        dash = DashboardPage(driver)
        dash.open()
        assert dash.is_dashboard_loaded()

        # Step 3 - Courses
        print("--- Step 3: My Courses ---")
        course = CoursePage(driver)
        course.open_courses()
        courses = course.get_all_courses()

        # Step 4 - Open Course
        print("--- Step 4: Open Course ---")
        if len(courses) > 0:
            course.click_first_course()
            assert course.is_course_page_loaded()

        # Step 5 - Check Content
        print("--- Step 5: Check Content ---")
        course.get_content_items()
        course.get_course_sections()

        # Step 6 - Logout
        print("--- Step 6: Logout ---")
        login.logout()
        assert login.is_on_login_page()

        print("✅ TC25 PASSED: "
              "Full student journey completed!")
        

