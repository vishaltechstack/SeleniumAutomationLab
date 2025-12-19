'''
Assertions are how you verify that your automation script did what it was supposed to do. Without them, Selenium just performs actions—but
you have no proof the page responded correctly.

In Selenium, assertions are not built-in (unlike some testing tools). 
You use Python’s built-in assert or a testing framework like unittest, 
pytest, or assertpy to check conditions.

Why Assertions Matter

• Catch bugs early (e.g., wrong page loaded, form not submitted).
• Make tests reliable and self-validating.
• Provide clear failure messages when something goes wrong.

Common Things to Assert:


What to Check                      Example Assertion                                                         Why It’s Useful

Page title                         assert driver.title == "Expected Title"                                   Wrong page?
Current URL                        assert "dashboard" in driver.current_url                                  Navigation fail
Element text                       assert element.text == "Success!"                                         Message wrong
Element visibility                 assert element.is_displayed()                                             Hidden?
Element presence in DOM            assert len(driver.find_elements(By.ID, "id")) > 0                         Not loaded
Checkbox/radio selected            assert checkbox.is_selected()                                             State wrong
Attribute value                    assert element.get_attribute("value") == "test"                           Input wrong
No error messages                  assert len(driver.find_elements(By.CLASS_NAME, "error")) == 0             Errors present
'''

'''
1. Basic Python assert (Quick & Simple)
Perfect for small scripts or learning.
'''

from selenium import webdriver
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

    # Fill form and submit
driver.find_element(By.NAME, "my-text").send_keys("Grok")
driver.find_element(By.CSS_SELECTOR, "button").click()

    # Assertion
message = driver.find_element(By.ID, "message").text
assert message == "Received!", f"Expected 'Received!' but got '{message}'"

print("Assertion passed – form submitted correctly!")

# If it fails → script raises AssertionError with your custom message.


'''
2. Using unittest Framework (Structured Testing)
Best for organized test suites.
'''
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By

class FormTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
    
    def test_form_submission(self):
        driver = self.driver
        driver.get("https://www.selenium.dev/selenium/web/web-form.html")
        
        driver.find_element(By.NAME, "my-text").send_keys("Selenium")
        driver.find_element(By.CSS_SELECTOR, "button").click()
        
        message = driver.find_element(By.ID, "message").text
        self.assertEqual(message, "Received!")  # Clear failure message
        self.assertIn("Received!", driver.page_source)  # Alternative
    
    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()


'''
Run with python test_file.py → nice pass/fail report.
Common unittest assertions:

    • self.assertEqual(a, b)
    • self.assertNotEqual(a, b)
    • self.assertTrue(condition)
    • self.assertFalse(condition)
    • self.assertIn(item, container)
    • self.assertNotIn(item, container)


3. Using pytest (Most Popular in 2025)
Cleaner, more powerful, widely used in modern Python testing.
'''
# test_form.py
from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

@pytest.fixture
def driver():
    d = webdriver.Chrome()
    yield d
    d.quit()

def test_form_submission(driver):
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    
    driver.find_element(By.NAME, "my-text").send_keys("Pytest + Selenium")
    driver.find_element(By.CSS_SELECTOR, "button").click()
    
    message = driver.find_element(By.ID, "message").text
    assert message == "Received!"
    assert driver.title.startswith("Web form")  # Multiple asserts OK!


'''
Run: pytest test_form.py -v → beautiful output, auto-discovers tests.

4. Soft Assertions (Collect All Failures)
Sometimes you want to check many things but continue running.
Use assertpy (install: pip install assertpy):
'''
from assertpy import assert_that

message = driver.find_element(By.ID, "message").text
title = driver.title

assert_that(message).is_equal_to("Received!")
assert_that(title).contains("Web form")
assert_that(driver.current_url).contains("submitted")

# If any fail → reports all at the end (with soft_assert)

'''
Or use pytest-soft-assertions plugin for soft asserts in pytest.

Best Practices

    • Combine with waits → assert only after element is ready:
'''
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

message = WebDriverWait(driver, 10).until(
    EC.text_to_be_present_in_element((By.ID, "message"), "Received!")
)
assert message  # True if text appeared

'''
• Good failure messages → help debug fast.
• Don’t assert too early → wait for dynamic content.
• Take screenshot on failure (especially in frameworks):
'''
def test_example(driver):
    try:
        assert False  # Force fail
    except AssertionError:
        driver.save_screenshot("failure.png")
        raise  # Re-raise to mark test failed


# Full Robust Example (pytest style)
def test_login_success(driver):
    driver.get("https://the-internet.herokuapp.com/login")
    
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button").click()
    
    # Wait and assert success message
    success = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )
    
    assert "You logged into a secure area!" in success.text
    assert "secure" in driver.current_url
    assert driver.find_element(By.CSS_SELECTOR, ".icon-signout").is_displayed()