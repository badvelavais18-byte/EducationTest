import pytest
import warnings
import urllib3
import logging

warnings.filterwarnings("ignore")
urllib3.disable_warnings()
logging.getLogger("selenium").setLevel(logging.CRITICAL)
logging.getLogger("urllib3").setLevel(logging.CRITICAL)
logging.getLogger("webdriver_manager").setLevel(logging.CRITICAL)
import os
import re
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://school.moodledemo.net"
USERNAME = "student"

os.environ['WDM_LOCAL'] = '1'
os.environ['WDM_SSL_VERIFY'] = '0'

def get_current_password():
    """Reads the current password directly from Moodle login page"""
    options = Options()
    options.add_argument("--headless")  # Run hidden
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    try:
        service = Service(ChromeDriverManager().install())
    except Exception:
        service = Service()
    driver = webdriver.Chrome(service=service, options=options)
    try:
        driver.get(BASE_URL + "/login/index.php")
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "username")))
        # Get page text and find password
        page_text = driver.find_element(
            By.TAG_NAME, "body").text
        # Look for pattern: "password moodleXX"
        match = re.search(
            r'password\s+(moodle\w+)', page_text, re.IGNORECASE)
        if match:
            pwd = match.group(1)
            print(f"\n✅ Auto-detected password: {pwd}")
            return pwd
        # Fallback passwords to try
        return "moodle26"
    except Exception as e:
        print(f"⚠️ Password detection failed: {e}")
        return "moodle26"
    finally:
        driver.quit()

# Detect password ONCE before all tests
CURRENT_PASSWORD = get_current_password()
print(f"\n🔑 Using password: {CURRENT_PASSWORD}")

@pytest.fixture()
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--ignore-certificate-errors")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    try:
        service = Service(ChromeDriverManager().install())
    except Exception:
        service = Service()
    driver = webdriver.Chrome(
        service=service, options=options)
    driver.set_page_load_timeout(60)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()

@pytest.fixture()
def password():
    """Provides current password to tests"""
    return CURRENT_PASSWORD