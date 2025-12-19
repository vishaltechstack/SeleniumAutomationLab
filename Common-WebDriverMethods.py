'''
The WebDriver instance (e.g., driver = webdriver.Chrome()) is the core object that controls the browser.
It provides dozens of methods for navigation, querying the page, managing the browser state, and more.
Here are the most commonly used WebDriver methods, grouped by category, with examples.

1. Navigation Methods


Method                    Description                                  Example

driver.get(url)           Loads a new web page                         driver.get("https://www.selenium.dev")
driver.current_url        Gets the current page URL (property)         print(driver.current_url)
driver.title              Gets the current page title (property)       assert "Selenium" in driver.title
driver.refresh()          Refreshes the current page                   driver.refresh()
driver.back()             Goes back one page in history                driver.back()
driver.forward()          Goes forward one page in history             driver.forward()

---------------------------------------------------------------
2. Browser Window Management


Method                                        Description                                      Example

driver.maximize_window()                      Maximizes the browser window                     driver.maximize_window()
driver.minimize_window()                      Minimizes the browser window (Selenium 4+)       driver.minimize_window()
driver.fullscreen_window()                    Full-screen mode (F11)                           driver.fullscreen_window()
driver.set_window_size(width, height)         Sets window size                                 driver.set_window_size(1280, 800)
driver.get_window_size()                      Returns dict with width/height                   print(driver.get_window_size())
driver.set_window_position(x, y)              Moves window to coordinates                      driver.set_window_position(0, 0)
driver.get_window_position()                  Returns dict with x/y

-------------------------------------------------------------
3. Page Source & Screenshots

Method                                       Description                                               Example

driver.page_source                           Returns full HTML source of current page                  print(driver.page_source[:500])
driver.save_screenshot("file.png")           Saves screenshot to file (returns True/False)             driver.save_screenshot("error.png")
driver.get_screenshot_as_png()               Returns screenshot as bytes                               with open("shot.png", "wb") as f: f.write(driver.get_screenshot_as_png())
driver.get_screenshot_as_base64()            Returns screenshot as base64 string                       Useful for reports

-------------------------------------------------------------
4. Session & Browser Control

Method                      Description                                          Example

driver.quit()               Closes all windows and ends session                  driver.quit() (use at end)
driver.close()              Closes only the current window/tab                   driver.close()
driver.session_id           Gets the current session ID                          print(driver.session_id)
driver.capabilities         Returns dictionary of browser capabilities           print(driver.capabilities['browserName'])

-------------------------------------------------------------
5. Cookies Management (Recap)

Method                              Description

driver.get_cookies()                Returns list of cookie dicts
driver.get_cookie(name)             Returns single cookie dict
driver.add_cookie(cookie_dict)      Adds a cookie
driver.delete_cookie(name)          Deletes a specific cookie
driver.delete_all_cookies()         Clears all cookies

-------------------------------------------------------------
6. Executing JavaScript

Method                                                Description                               Example

driver.execute_script(script, *args)                  Executes JavaScript in browser            driver.execute_script("alert('Hi!');")
                                                      Can return values                         title = driver.execute_script("return document.title;")
driver.execute_async_script(script, *args)            For async JS (e.g., callbacks)            Advanced use

-------------------------------------------------------------
7. Window/Tab Handling (Brief – Full lesson later)

Method                                   Description

driver.window_handles                    List of all window/tab handles
driver.current_window_handle             Current active window handle
driver.switch_to.window(handle)          Switch to another tab/window

-------------------------------------------------------------
8. Other Useful Methods

Method                                       Description

driver.implicitly_wait(time)                 Sets global implicit wait (avoid if using explicit)
driver.switch_to.alert                       Switches to JavaScript alert
driver.switch_to.frame(frame)                Switches into iframe
driver.switch_to.default_content()           Back to main page from iframe
'''

# Quick Cheat Sheet Example
from selenium import webdriver

driver = webdriver.Chrome()

driver.maximize_window()
driver.get("https://www.selenium.dev")

print("Title:", driver.title)
print("URL:", driver.current_url)

driver.save_screenshot("homepage.png")

# Navigate
driver.get("https://www.google.com")
driver.back()  # Back to Selenium site

driver.refresh()

driver.quit()