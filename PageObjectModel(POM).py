'''
Page Object Model (POM) is a design pattern that makes your Selenium tests clean, maintainable, reusable, and scalable.
Instead of scattering locators and actions throughout test scripts, POM encapsulates each page (or major page section) into its own class.

Core Benefits of POM

    • Maintainability: If a locator changes (e.g., button ID updated), fix it in one place.
    • Readability: Tests read like English: login_page.login("user", "pass")
    • Reusability: Reuse page objects across multiple tests.
    • Separation of concerns: Tests focus on logic; page objects handle UI interactions.
    • Less duplication: Common actions (login, logout) defined once.
'''

# Folder Structure Example
'''
project/
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── dashboard_page.py
│   └── search_results_page.py
├── tests/
│   └── test_search.py
├── locators.py  # Optional: centralize all locators
└── conftest.py  # For pytest fixtures
'''




# 1. BasePage Class (Common functionality for all pages)
# pages/base_page.py
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def wait_for_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def type_text(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text
    
# 2. Page Class Example: Login Page
# pages/login_page.py
from selenium.webdriver.common.by import By
from .base_page import BasePage

class LoginPage(BasePage):
    # Locators (tuple: (By.TYPE, "value"))
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_MESSAGE = (By.ID, "flash")

    def open(self, url):
        self.driver.get(url)
        return self

    def enter_username(self, username):
        self.type_text(self.USERNAME, username)

    def enter_password(self, password):
        self.type_text(self.PASSWORD, password)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        """High-level method – most used"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return DashboardPage(self.driver)  # Return next page

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
    
# 3. Another Page: Dashboard Page
# pages/dashboard_page.py
from selenium.webdriver.common.by import By
from .base_page import BasePage

class DashboardPage(BasePage):
    WELCOME_MESSAGE = (By.CSS_SELECTOR, "h1")
    LOGOUT_LINK = (By.LINK_TEXT, "Logout")

    def is_logged_in(self):
        return "Welcome" in self.get_text(self.WELCOME_MESSAGE)

    def logout(self):
        self.click(self.LOGOUT_LINK)
        return LoginPage(self.driver)

# 4. Test Using POM (with pytest)
# tests/test_login.py
import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

@pytest.fixture
def login_page(driver):
    return LoginPage(driver).open("https://the-internet.herokuapp.com/login")

def test_successful_login(login_page):
    dashboard = login_page.login("tomsmith", "SuperSecretPassword!")
    
    assert dashboard.is_logged_in()
    assert "secure" in login_page.driver.current_url

def test_invalid_login(login_page):
    login_page.login("wrong", "wrong")
    
    assert "Your username is invalid!" in login_page.get_error_message()

'''
Advanced POM Techniques

    • Page Factory Style (Optional – using decorators)
      Some prefer lazy loading:
'''
from selenium.webdriver.support.page_factory import PageFactory

class LoginPage(BasePage):
    username = (By.ID, "username")  # Will be auto-initialized


# Centralized Locators (for very large projects)
# locators.py
class LoginLocators:
    USERNAME = (By.ID, "username")
    # ...


# Component Objects - For reusable UI components (e.g., navbar, modal, table):
class Navbar:
    def __init__(self, driver):
        self.driver = driver
    
    def go_to_profile(self):
        # click profile link
        pass