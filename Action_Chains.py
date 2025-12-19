'''
ActionChains is a powerful Selenium feature for performing complex user interactions that go beyond simple click() or send_keys(). 
It allows you to chain multiple actions together (e.g., mouse movements, drags, key presses) and then execute them in sequence—perfect for mimicking real user behavior.

Common use cases:

    • Hover over an element (to reveal menus/tooltips)
    • Drag and drop
    • Right-click (context menu)
    • Double-click
    • Click and hold
    • Keyboard shortcuts (Ctrl+C, etc.)
    • Complex sequences like moving to an element and then clicking a sub-element
'''
# Imports and Setup

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
actions = ActionChains(driver)  # Create an ActionChains instance

'''
Key Methods:

Method                                                  Description                                                                       Example 

Usagemove_to_element(element)                           Hover mouse over an element                                                       Hover menus
click(element)                                          Click on an element (or left-click at current position if no element)             Standard click
double_click(element)                                   Double-click an element                                                           Select text
context_click(element)                                  Right-click an element                                                            Open context menu
click_and_hold(element)                                 Click and hold (for drag start)                                                   Drag source
release(element)                                        Release mouse button                                                              Drag end
drag_and_drop(source, target)                           Drag from source to target element                                                Reordering
drag_and_drop_by_offset(source, xoffset, yoffset)       Drag by pixel offset                                                              Precise movement
send_keys("text")                                       Type keys (including special keys)                                                Shortcuts
key_down(Keys.CONTROL)                                  Press and hold a modifier key                                                     Multi-select
key_up(Keys.CONTROL)                                    Release a modifier key
pause(seconds)                                          Add delay between actions                                                         Slow down sequence
perform()                                               Executes the entire chain (mandatory at the end)
''' 

# 1. Hover Over an Element
menu = driver.find_element(By.ID, "main-menu")
submenu = driver.find_element(By.ID, "submenu-item")

actions.move_to_element(menu).pause(1).move_to_element(submenu).click().perform()

# 2. Drag and Drop
source = driver.find_element(By.ID, "draggable")
target = driver.find_element(By.ID, "droppable")

actions.drag_and_drop(source, target).perform()    # Method 1: Direct helper

actions.click_and_hold(source).move_to_element(target).release().perform()      # Method 2: Manual (more control)

actions.click_and_hold(source).move_by_offset(100, 50).release().perform()      # Method 3: By offset (e.g., move 100px right, 50px down)

# 3. Right-Click (Context Click)
element = driver.find_element(By.ID, "my-element")
actions.context_click(element).perform()          # Then you can chain to select from context menu

# 4. Keyboard Shortcuts (e.g., Select All + Copy)
textbox = driver.find_element(By.ID, "editable")

actions.move_to_element(textbox).click() \
       .key_down(Keys.CONTROL).send_keys("a").send_keys("c") \
       .key_up(Keys.CONTROL).perform()

# 5. Double-Click
element = driver.find_element(By.ID, "double-click-me")
actions.double_click(element).perform()

'''
Best Practices

    • Always end with .perform() — otherwise nothing happens.
    • Chain actions fluently (using \ or in one line).
    • Use explicit waits before actions to ensure elements are interactable:
'''
element = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.ID, "hover-me"))
)
actions.move_to_element(element).perform()

'''
    • Reset actions if needed: actions.reset_actions() (rarely used).
    • For long sequences, add .pause(0.5) to make it more human-like (also helps avoid detection in some cases).
    • ActionChains works with both mouse and keyboard actions in the same chain.
'''