from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium import webdriver

'''
Modern web apps often load elements dynamically (via AJAX, JavaScript, etc.), 
leading to race conditions where Selenium tries to interact with elements before they're ready.
This causes flaky tests with errors like NoSuchElementException or ElementNotInteractableException.

Proper waits synchronize your script with the page state, making automation reliable.

Avoid These
    • time.sleep(seconds): Fixed "hard" wait. It always pauses for the full time, even if the element is ready sooner—slowing tests unnecessarily. Use only for debugging.

1. Implicit Wait

    • What it does: Globally tells the driver to poll the DOM for a set time when trying to find an element(s). Applies to allfind_element/find_elements calls.
    
    • Default: 0 seconds (no wait).
    
    • Pros: Simple for beginners.
    
    • Cons: Affects entire session; can lead to longer-than-needed waits; unpredictable when mixed with explicit waits.
'''
webdriver.implicitly_wait(10)  # Wait up to 10 seconds for any element lookup
element = webdriver.find_element(By.ID, "my-id")  # Will poll up to 10s

'''
Best practice: Avoid in most cases, especially with explicit waits (can cause total wait = implicit + explicit).

2. Explicit Wait (Recommended)

    • What it does: Waits only for a specific condition on a specific element, up to a timeout. Polls every ~500ms by default.
    
    • Key classes:
        • WebDriverWait
        • expected_conditions (as EC): Pre-built conditions.
'''
wait = WebDriverWait(webdriver, timeout=10)  # Max 10 seconds

# Wait for presence in DOM
element = wait.until(EC.presence_of_element_located((By.ID, "my-id")))

# Wait for visibility (present + displayed)
visible_element = wait.until(EC.visibility_of_element_located((By.ID, "my-id")))

# Wait for clickability (visible + enabled)
clickable = wait.until(EC.element_to_be_clickable((By.ID, "submit-btn")))
clickable.click()

'''
Common Expected Conditions:

Condition                                       Use Case

title_is("Page Title")                          Page title matches
presence_of_element_located                     Element in DOM (not necessarily visible)
visibility_of_element_located                   Element visible
element_to_be_clickable                         Visible and enabled
text_to_be_present_in_element                   Specific text in element
invisibility_of_element_located                 Element disappears (e.g., loader)
alert_is_present()                              JavaScript alert appears

You can also use a lambda for custom conditions:
'''
wait.until(lambda d: d.find_element(By.ID, "result").text == "Success")

'''
3. Fluent Wait (Advanced Explicit Wait)

    • Extends explicit wait with custom polling frequency and ignored exceptions.
'''
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException

wait = WebDriverWait(
    webdriver,
    timeout=10,
    poll_frequency=0.5,  # Check every 0.5 seconds
    ignored_exceptions=[NoSuchElementException, StaleElementReferenceException]
)

element = wait.until(EC.visibility_of_element_located((By.ID, "dynamic-element")))

'''
Useful when elements temporarily throw exceptions during loading.

Best Practices (Selenium Official Recommendations)

• Prefer explicit waits for specific elements/conditions—they're precise and faster overall.
• Never mix implicit + explicit waits → Unpredictable timeouts.
• Set implicit wait to 0 if using explicit waits.
• Use reasonable timeouts (e.g., 10-20 seconds).
• For page loads: Wait for a key element instead of full load (no reliable "page fully loaded" in modern SPAs).
• Combine with good locators (prefer ID/CSS over XPath for speed).
'''