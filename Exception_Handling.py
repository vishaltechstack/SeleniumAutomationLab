'''
Selenium scripts often fail due to dynamic web pages, network issues, or unexpected site changes. Without proper exception handling, your script crashes on the first problem. Good exception handling makes your automation robust, reliable, and debuggable.
Common Selenium Exceptions
Here are the most frequent ones you’ll encounter:



ExceptionWhen it happensTypical causeNoSuchElementExceptionElement not foundBad locator, element not loaded yetTimeoutExceptionWait timed out (e.g., WebDriverWait)Element takes too long or never appearsElementNotInteractableExceptionElement exists but can't be clicked/typedHidden, disabled, overlayStaleElementReferenceExceptionElement no longer attached to DOMPage refreshed or DOM updatedElementClickInterceptedExceptionSomething blocks the click (e.g., overlay/modal)Popup, loader, adUnexpectedAlertPresentExceptionAlert appears when not expectedSudden JS alertNoAlertPresentExceptionTrying to switch to non-existent alertAlert already closedWebDriverExceptionGeneral driver issues (browser crash, etc.)Browser closed unexpectedly
All inherit from base Selenium exceptions → easy to catch broadly.
Best Practices

Catch specific exceptions first → precise handling.
Use try-except with waits → most reliable pattern.
Log or print useful info → helps debugging.
Optionally retry → for flaky elements.
Always clean up → use finally or context managers.
'''

# 1. Basic: Handle NoSuchElement

from selenium.common.exceptions import NoSuchElementException

try:
    element = driver.find_element(By.ID, "submit-btn")
    element.click()
except NoSuchElementException:
    print("Submit button not found – maybe page changed?")
    # Continue or fail gracefully

# 2. With Explicit Wait (Recommended Pattern)

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

try:
    button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "submit"))
    )
    button.click()
except TimeoutException:
    print("Button never became clickable within 10 seconds")
    # Take screenshot for debug
    driver.save_screenshot("timeout_error.png")

# 3. Handle Stale Element (Common in Dynamic Pages)

from selenium.common.exceptions import StaleElementReferenceException

def click_safe(element):
    try:
        element.click()
    except StaleElementReferenceException:
        print("Element went stale – refinding...")
        # Refind and retry
        new_element = driver.find_element(By.ID, element.get_attribute("id"))
        new_element.click()

# Usage
btn = driver.find_element(By.ID, "dynamic-btn")
click_safe(btn)

# 4. Multiple Exceptions at Once

from selenium.common.exceptions import (NoSuchElementException,
                                        ElementNotInteractableException,
                                        TimeoutException)

try:
    element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "my-input"))
    )
    element.send_keys("test")
except (TimeoutException, NoSuchElementException):
    print("Element not found or timed out")
except ElementNotInteractableException:
    print("Element found but not interactable (maybe covered)")

# 5. Broad Catch with Finally (Cleanup)

try:
    driver.get("https://example.com")
    # Your actions...
except Exception as e:  # Catch-all (use sparingly)
    print(f"Unexpected error: {type(e).__name__} - {e}")
finally:
    driver.quit()  # Always close browser

# 6. Retry Logic for Flaky Tests

from selenium.common.exceptions import TimeoutException
import time

def wait_and_click(by, locator, max_attempts=3):
    for attempt in range(1, max_attempts + 1):
        try:
            element = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((by, locator))
            )
            element.click()
            return  # Success → exit
        except TimeoutException:
            print(f"Attempt {attempt} failed")
            if attempt == max_attempts:
                raise  # Re-raise after last try
            time.sleep(2)  # Short pause before retry


# Pro Tips

# • Take screenshots on failure:
driver.save_screenshot(f"error_{time.time()}.png")

# • Log page source:
with open("page_source.html", "w", encoding="utf-8") as f:
    f.write(driver.page_source)

'''
• Use pytest + selenium for professional frameworks with built-in retries.
• Never ignore exceptions silently → always log or handle.
'''

# Full Robust Example
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import *

driver = webdriver.Chrome()

try:
    driver.get("https://www.selenium.dev/selenium/web/dynamic.html")
    
    # Safe click with wait
    reveal_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "reveal"))
    )
    reveal_btn.click()
    
    # Wait for revealed text box
    text_box = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "revealed"))
    )
    text_box.send_keys("Hello Selenium!")

except TimeoutException as e:
    print("Timeout waiting for element:", e)
    driver.save_screenshot("timeout.png")
except Exception as e:
    print("Unexpected error:", type(e).__name__, e)
finally:
    driver.quit()