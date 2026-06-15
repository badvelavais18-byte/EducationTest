from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

BASE_URL = "https://school.moodledemo.net"

class QuizPage:

    QUIZ_LINKS    = (By.CSS_SELECTOR,
        ".modtype_quiz a, .activity.quiz a")
    START_BTN     = (By.CSS_SELECTOR,
        "button[type='submit'], "
        ".quizstartbuttondiv input, "
        "[value*='Attempt'], [value*='attempt']")
    QUESTIONS     = (By.CSS_SELECTOR,
        ".que, .question, .qn_buttons")
    ANSWERS       = (By.CSS_SELECTOR,
        ".answer input[type='radio'], "
        ".answer input[type='checkbox']")
    NEXT_BTN      = (By.CSS_SELECTOR,
        "[value*='Next'], input[name='next']")
    FINISH_BTN    = (By.CSS_SELECTOR,
        "[value*='Finish'], "
        "input[name='finishattempt']")
    SUBMIT_BTN    = (By.CSS_SELECTOR,
        "[value*='Submit'], "
        "button[type='submit']")
    RESULT_SCORE  = (By.CSS_SELECTOR,
        ".grade, .quizreviewsummary, "
        ".generaltable .cell")
    TIMER         = (By.CSS_SELECTOR,
        ".timer, #quiz-timer, .countdown")
    QUIZ_HEADING  = (By.CSS_SELECTOR,
        ".activityname, h2, .page-header-headings")

    def __init__(self, driver):
        self.driver = driver
        self.wait   = WebDriverWait(driver, 15)

    def find_quiz_in_course(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Finding Quiz Activities")
        print("="*50)
        try:
            quizzes = self.driver.find_elements(
                *self.QUIZ_LINKS)
            print(f"✅ Quizzes found: {len(quizzes)}")
            time.sleep(10)
            return len(quizzes)
        except Exception as e:
            print(f"❌ Quiz search error: {e}")
            return 0

    def open_first_quiz(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Opening First Quiz")
        print("="*50)
        try:
            quizzes = self.wait.until(
                EC.presence_of_all_elements_located(
                    self.QUIZ_LINKS))
            # Scroll to quiz first
            self.driver.execute_script(
                "arguments[0].scrollIntoView(true);",
                quizzes[0])
            time.sleep(2)
            # Use JS click to bypass overlay
            self.driver.execute_script(
                "arguments[0].click();",
                quizzes[0])
            print("✅ Quiz page opened!")
            time.sleep(10)
        except Exception as e:
            print(f"❌ Quiz open error: {e}")
    def start_quiz(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Starting Quiz Attempt")
        print("="*50)
        try:
            btn = self.wait.until(
                EC.element_to_be_clickable(
                    self.START_BTN))
            btn.click()
            print("✅ Quiz attempt started!")
            time.sleep(10)
            return True
        except Exception as e:
            print(f"❌ Start quiz error: {e}")
            return False

    def get_question_count(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Counting Quiz Questions")
        print("="*50)
        try:
            questions = self.driver.find_elements(
                *self.QUESTIONS)
            print(f"✅ Questions found: {len(questions)}")
            time.sleep(10)
            return len(questions)
        except Exception as e:
            print(f"❌ Question count error: {e}")
            return 0

    def answer_first_question(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Answering Quiz Question")
        print("="*50)
        try:
            answers = self.wait.until(
                EC.presence_of_all_elements_located(
                    self.ANSWERS))
            answers[0].click()
            print(f"✅ Answer selected!")
            time.sleep(10)
            return True
        except Exception as e:
            print(f"❌ Answer error: {e}")
            return False

    def check_timer(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Checking Quiz Timer")
        print("="*50)
        try:
            timer = self.driver.find_elements(
                *self.TIMER)
            if timer:
                print(f"✅ Timer found: {timer[0].text}")
                time.sleep(10)
                return True
            print("⚠️ No timer on this quiz!")
            time.sleep(10)
            return False
        except Exception as e:
            print(f"❌ Timer error: {e}")
            return False

    def submit_quiz(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Submitting Quiz")
        print("="*50)
        try:
            btn = self.wait.until(
                EC.element_to_be_clickable(
                    self.FINISH_BTN))
            btn.click()
            print("✅ Quiz submitted!")
            time.sleep(10)
            return True
        except Exception as e:
            print(f"❌ Submit error: {e}")
            return False

    def get_quiz_result(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Checking Quiz Results/Score")
        print("="*50)
        try:
            result = self.wait.until(
                EC.presence_of_element_located(
                    self.RESULT_SCORE))
            print(f"✅ Result found: {result.text}")
            time.sleep(10)
            return result.text
        except Exception as e:
            print(f"❌ Result error: {e}")
            return ""

    def is_quiz_page_loaded(self):
        print("\n" + "="*50)
        print("🔍 TESTING: Verifying Quiz Page Loaded")
        print("="*50)
        try:
            self.wait.until(
                EC.url_contains("quiz"))
            print("✅ Quiz page loaded!")
            time.sleep(10)
            return True
        except:
            print("❌ Quiz page not loaded!")
            return False

    def get_current_url(self):
        return self.driver.current_url