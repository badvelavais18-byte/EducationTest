from conftest import CURRENT_PASSWORD
import pytest
from pages.login_page import LoginPage

class TestLogin:

    def test_valid_login(self, driver):
        """TC01 - Valid student login"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 01: Valid Login Test")
        print("="*50)
        page = LoginPage(driver)
        page.open()
        page.login("student", "moodle")
        assert page.is_login_successful(), \
            "Login should succeed!"
        print("✅ TC01 PASSED: Valid login works!")

    def test_invalid_password(self, driver):
        """TC02 - Wrong password"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 02: Invalid Password Test")
        print("="*50)
        page = LoginPage(driver)
        page.open()
        page.login("student", "wrongpass")
        assert page.is_on_login_page(), \
            "Should stay on login page!"
        error = page.get_error_message()
        assert len(error) > 0
        print("✅ TC02 PASSED: Wrong password blocked!")

    def test_invalid_username(self, driver):
        """TC03 - Wrong username"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 03: Invalid Username Test")
        print("="*50)
        page = LoginPage(driver)
        page.open()
        page.login("wronguser", "moodle")
        assert page.is_on_login_page(), \
            "Should stay on login page!"
        print("✅ TC03 PASSED: Wrong username blocked!")

    def test_empty_credentials(self, driver):
        """TC04 - Empty fields"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 04: Empty Credentials Test")
        print("="*50)
        page = LoginPage(driver)
        page.open()
        page.login("", "")
        assert page.is_on_login_page(), \
            "Should stay on login page!"
        print("✅ TC04 PASSED: Empty fields blocked!")

    def test_login_logout(self, driver):
        """TC05 - Login then logout"""
        print("\n" + "="*50)
        print("🧪 TEST CASE 05: Login & Logout Test")
        print("="*50)
        page = LoginPage(driver)
        page.open()
        page.login("student", "moodle")
        assert page.is_login_successful()
        page.logout()
        assert page.is_on_login_page(), \
            "Should return to login!"
        print("✅ TC05 PASSED: Login/Logout works!")

