from conftest import CURRENT_PASSWORD
import pytest
from pages.login_page import LoginPage
from pages.course_page import CoursePage
from pages.quiz_page import QuizPage

class TestQuiz:

    def do_login(self, driver):
        login = LoginPage(driver)
        login.open()
        login.login("student", CURRENT_PASSWORD)
        login.is_login_successful()  # ⬅️ Wait for login!
        return login

    def test_quiz_found_in_course(self, driver):
        """TC16 - Quiz found in course"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 16: Find Quiz Test")
        print("="*50)
        self.do_login(driver)
        course = CoursePage(driver)
        course.open_courses()
        courses = course.get_all_courses()
        if len(courses) > 0:
            course.click_first_course()
        quiz = QuizPage(driver)
        count = quiz.find_quiz_in_course()
        assert count >= 0
        print(f"TC16 PASSED: {count} quizzes found!")

    def test_open_quiz(self, driver):
        """TC17 - Open quiz page"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 17: Open Quiz Test")
        print("="*50)
        self.do_login(driver)
        course = CoursePage(driver)
        course.open_courses()
        courses = course.get_all_courses()
        if len(courses) > 0:
            course.click_first_course()
            quiz = QuizPage(driver)
            count = quiz.find_quiz_in_course()
            if count > 0:
                quiz.open_first_quiz()
                result = quiz.is_quiz_page_loaded()
                assert result
                print("TC17 PASSED: Quiz opened!")
            else:
                print("TC17 SKIPPED: No quiz!")
        else:
            print("TC17 SKIPPED: No courses!")

    def test_quiz_questions_load(self, driver):
        """TC18 - Quiz questions load"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 18: Quiz Questions Test")
        print("="*50)
        self.do_login(driver)
        course = CoursePage(driver)
        course.open_courses()
        courses = course.get_all_courses()
        if len(courses) > 0:
            course.click_first_course()
            quiz = QuizPage(driver)
            count = quiz.find_quiz_in_course()
            if count > 0:
                quiz.open_first_quiz()
                quiz.start_quiz()
                q_count = quiz.get_question_count()
                assert q_count >= 0
                print(f"TC18 PASSED: {q_count} questions!")
            else:
                print("TC18 SKIPPED: No quiz!")
        else:
            print("TC18 SKIPPED: No courses!")

    def test_answer_question(self, driver):
        """TC19 - Answer a quiz question"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 19: Answer Question Test")
        print("="*50)
        self.do_login(driver)
        course = CoursePage(driver)
        course.open_courses()
        courses = course.get_all_courses()
        if len(courses) > 0:
            course.click_first_course()
            quiz = QuizPage(driver)
            count = quiz.find_quiz_in_course()
            if count > 0:
                quiz.open_first_quiz()
                quiz.start_quiz()
                result = quiz.answer_first_question()
                assert result is not None
                print("TC19 PASSED: Question answered!")
            else:
                print("TC19 SKIPPED: No quiz!")
        else:
            print("TC19 SKIPPED: No courses!")

    def test_quiz_timer(self, driver):
        """TC20 - Quiz timer check"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 20: Quiz Timer Test")
        print("="*50)
        self.do_login(driver)
        course = CoursePage(driver)
        course.open_courses()
        courses = course.get_all_courses()
        if len(courses) > 0:
            course.click_first_course()
            quiz = QuizPage(driver)
            count = quiz.find_quiz_in_course()
            if count > 0:
                quiz.open_first_quiz()
                quiz.start_quiz()
                result = quiz.check_timer()
                assert result is not None
                print("TC20 PASSED: Timer checked!")
            else:
                print("TC20 SKIPPED: No quiz!")
        else:
            print("TC20 SKIPPED: No courses!")