'''
Once you locate a WebElement (using find_element() or find_elements()), you can interact with it using a variety of built-in methods.
These methods let you perform actions, retrieve information, and check states.
Here are the most commonly used WebElement methods, with descriptions and examples.

1. Interaction Methods

Method                            Description                                                 Example

element.click()                   Clicks the element                                          button.click()
element.send_keys("text")         Types text into an input field (or simulates keys)          input_field.send_keys("Hello")
element.clear()                   Clears a text field (e.g., <input> or <textarea>)           input_field.clear()
element.submit()                  Submits a form (if the element is inside a <form>)          search_box.submit() (alternative to clicking submit button)

--------------------------------------------------------------------
2. Information Retrieval Methods

Method                                   Description                                                 Example
element.text                             Returns the visible (inner) text of the element             print(header.text) → "Welcome"
element.get_attribute("attr")            Gets the value of a specified attribute                     element.get_attribute("href") → link URL
element.get_property("prop")             Gets DOM property (e.g., "value", "checked")                input.get_property("value") → current input value
element.tag_name                         Returns the HTML tag name (lowercase)                       element.tag_name → "div"
element.id                               Returns the ID attribute (if present)                       element.id → "submit-btn"
element.size                             Returns dict with {'height': h, 'width': w}                 print(element.size)
element.location                         Returns dict with {'x': x, 'y': y} (position)               print(element.location)
element.rect                             Returns dict with size + location                           Combines size and location

--------------------------------------------------------------------
3. State Checking Methods (Return Boolean)

Method                           Description                                       Example

element.is_displayed()           True if element is visible to the user            Check before clicking
element.is_enabled()             True if element is enabled (not disabled)         button.is_enabled()
element.is_selected()            True if checkbox/radio/option is selected         checkbox.is_selected()

--------------------------------------------------------------------
4. Advanced / Less Common


Method                                          Description

element.parent                                  Returns the parent WebElement (Selenium 4+)
element.screenshot("file.png")                  Takes screenshot of just this element
element.value_of_css_property("prop")           Gets computed CSS value (e.g., "color")
'''

# Practical Examples
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")

# Find elements
text_input = driver.find_element(By.NAME, "my-text")
submit_btn = driver.find_element(By.CSS_SELECTOR, "button")
message = driver.find_element(By.ID, "message")

# Interactions
text_input.clear()
text_input.send_keys("Selenium Rocks!")
submit_btn.click()

# Retrieve info
print("Button text:", submit_btn.text)                    # "Submit"
print("Input value:", text_input.get_property("value"))   # "Selenium Rocks!"
print("Message displayed:", message.is_displayed())       # True
print("Message text:", message.text)                      # "Received!"

# Attributes
link = driver.find_element(By.LINK_TEXT, "Return to index")
print("Link href:", link.get_attribute("href"))

# Size and position
print("Button size:", submit_btn.size)                    # {'height': 38, 'width': 200}
print("Button location:", submit_btn.location)

driver.quit()

'''
Key Differences to Remember

Method                             Use Case
.text                              Visible text only (not hidden or input values)
.get_attribute("value")            Gets the attribute value (even if not current)
.get_property("value")             Gets the current DOM property (recommended for inputs)
.get_attribute("class")            Gets class attribute string
'''

# Always wait for elements to be interactable before using methods:
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

clickable = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "btn"))
)
clickable.click()

# Use .get_property("value") for input fields instead of .text (inputs have no visible text).
# Combine with assertions:
assert submit_btn.is_enabled()
assert "Received!" in message.text