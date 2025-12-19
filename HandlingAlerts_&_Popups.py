'''
These are the small browser windows that pop up (JavaScript alerts, confirmations, prompts).
They block everything until handled. If you ignore them, you get UnexpectedAlertPresentException → your script crashes.

There are 3 main types (all handled the same way in Selenium):


Type            What it shows               Buttons / Input                            Real example
Alert           Simple message              only “OK”                                  “Welcome! Click OK to continue”
Confirm         “Are you sure?”             “OK” + “Cancel”                            Delete confirmation
Prompt          Message + text box          Text input + “OK” / “Cancel”               “Enter your name:”
'''

# Needed imports
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoAlertPresentException

'''
----------------------
How to Handle Them
----------------------
'''

# 1. Switch to the Alert
alert = driver.switch_to.alert   # or Alert(driver)

'''
Do One of These Actions

Action                          Code                                       When to use

Read the message                print(alert.text)                          Verify what it says
Accept (click OK)               alert.accept()                             Confirm / proceed
Dismiss (click Cancel)          alert.dismiss()                            Cancel / close
Type into prompt                alert.send_keys("Your answer")             Prompt needs input

2. Best Way: Always Use Explicit Wait (Never Fail)
Never do driver.switch_to.alert directly → it crashes if no alert appears yet.

Use this safe pattern every time:
'''

wait = WebDriverWait(driver, 10)   # max 10 seconds

try:
    alert = wait.until(EC.alert_is_present())
    print("Alert text:", alert.text)

    # Choose what you want:
    alert.accept()          # OK
    # or alert.dismiss()    # Cancel
    # or alert.send_keys("Hello") then alert.accept()

except TimeoutException:
    print("No alert appeared – good!")

'''
Quick Tips to Never Get Stuck Again:

• Always wrap in try-except TimeoutException → script never crashes
• If you get UnexpectedAlertPresentException: Add the wait code above before the line that fails
• File upload popup? → Not an alert! Use element.send_keys("C:/path/to/file.jpg")
• Login popup (username/password box)? → Not an alert! Use URL like: https://user:pass@website.com
• New browser tab/window? → Use driver.switch_to.window(new_handle) (ask me next if you want that lesson)
'''