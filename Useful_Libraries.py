from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

'''
1. from selenium import webdriver

    • Purpose: Imports the main webdriver module, which contains classes to launch and control browsers.
    
    • Key usage:
        • Create browser instances: e.g., driver = webdriver.Chrome() (Chrome), webdriver.Firefox() (Firefox), webdriver.Edge(), etc.
        • Selenium Manager (built-in since Selenium 4) automatically handles downloading the required browser drivers—no manual setup needed in most cases.

    • Common methods on the driver:
        • driver.get(url): Navigate to a page.
        • driver.quit(): Close the browser.
        • driver.title, driver.current_url, etc.

    • This is the foundation for any Selenium script.


2. from selenium.webdriver.common.keys import Keys

    • Purpose: Imports the Keys class, which represents special keyboard keys (not regular letters/numbers).

    • Why needed: Regular text is sent via element.send_keys("hello"), but special keys require Keys.

    • Common examples:
        • Keys.RETURN or Keys.ENTER: Press Enter.
        • Keys.ESCAPE: Press Esc.
        • Keys.SPACE: Spacebar.
        • Keys.TAB: Tab key.
        • Keys.ARROW_DOWN: Down arrow.
        • Keys.CONTROL (or Keys.COMMAND on Mac) for shortcuts, e.g., element.send_keys(Keys.CONTROL + "a") to select all.

    • Usage: element.send_keys("search term" + Keys.RETURN) to type and submit a form.


3. from selenium.webdriver.common.by import By

    • Purpose: Imports the By class, which defines strategies for locating elements on a webpage.

    • Why needed: Methods like driver.find_element() or find_elements() require a locator strategy.

    • Common locator types (used as By.<TYPE>):

    Locator                        Example Usage                                 Best For

    By.ID                          By.ID, "username"                             Unique IDs
    By.NAME                        By.NAME, "q"                                  Form fields
    By.CLASS_NAME                  By.CLASS_NAME, "btn"                          CSS classes
    By.TAG_NAME                    By.TAG_NAME, "div"                            HTML tags
    By.CSS_SELECTOR                By.CSS_SELECTOR, "button.submit"              Complex CSS
    By.XPATH                       By.XPATH, "//input[@type='text']"             Advanced/relative paths
    By.LINK_TEXT                   By.LINK_TEXT, "Click here"                    Exact link text
    By.PARTIAL_LINK_TEXT           By.PARTIAL_LINK_TEXT, "Click"                 Partial link text

'''