'''
Cookies are small pieces of data that websites store in your browser (e.g., session IDs, preferences, login tokens).
Selenium lets you fully control them—useful for:

• Maintaining login sessions across multiple tests/scripts
• Deleting tracking cookies
• Adding custom cookies (e.g., to bypass login)
• Debugging authentication issues

Key Methods (All on the driver object)

Method                                   Description                                               Example Usage

driver.get_cookies()                     Returns a list of all cookies (as dictionaries)           View current cookies
driver.get_cookie(name)                  Returns a single cookie dict by name (or None)            Check specific cookie
driver.add_cookie(cookie_dict)           Adds a new cookie (must be valid dict)                    Inject session cookie
driver.delete_cookie(name)               Deletes a specific cookie by name                         Remove one cookie
driver.delete_all_cookies()              Clears all cookies for the current domain                 Start fresh

Cookie Dictionary Format
'''
# Each cookie is a dictionary with these required keys:
{
    'name': 'cookie_name',
    'value': 'cookie_value',
    'domain': '.example.com',      # Optional but recommended
    'path': '/',                   # Usually '/'
    'expiry': 1736985600,          # Optional: Unix timestamp (int)
    'secure': True/False,          # Optional
    'httpOnly': True/False,        # Optional
    'sameSite': 'Lax' or 'Strict' or 'None'  # Optional (modern browsers)
}

# 1. View All Current Cookies

driver.get("https://example.com")
cookies = driver.get_cookies()
for cookie in cookies:
    print(f"{cookie['name']} = {cookie['value']}")

# 2. Save Cookies to File (Persist Login Session)

import json

# After logging in manually or via script
driver.get("https://your-site.com/dashboard")  # Ensure you're on the right domain

cookies = driver.get_cookies()
with open("cookies.json", "w") as f:
    json.dump(cookies, f)

print("Cookies saved!")

# 3. Load Cookies from File (Skip Login Next Time)

import json

driver.get("https://your-site.com")  # Must visit domain FIRST

with open("cookies.json", "r") as f:
    cookies = json.load(f)

for cookie in cookies:
    # Skip expiry if causing issues (some browsers reject old ones)
    if 'expiry' in cookie:
        del cookie['expiry']  # Optional: remove to avoid rejection
    driver.add_cookie(cookie)

driver.refresh()  # Or navigate to protected page
print("Logged in via saved cookies!")

# 4. Delete Specific or All Cookies

# Delete one
driver.delete_cookie("sessionid")

# Or clear everything
driver.delete_all_cookies()

# 5. Add a Custom Cookie (e.g., for Testing)

driver.get("https://httpbin.org/cookies")  # Test page

driver.add_cookie({
    'name': 'my_test_cookie',
    'value': 'hello_selenium',
    'domain': 'httpbin.org',
    'path': '/'
})

driver.refresh()
print(driver.get_cookie("my_test_cookie"))  # Should show your cookie

'''
Important Notes & Best Practices

• Domain must match: You can only add cookies for the current domain (or subdomains with leading .).
    • Visit the site first with driver.get(url) before adding cookies.

• Secure/HTTPOnly cookies: Selenium can read most, but some HTTPOnly cookies are hidden from JavaScript (still visible via get_cookies()).
• Expiry: If adding a cookie with past expiry, it gets ignored. Omit expiry for session cookies.
• SameSite: Modern sites use SameSite=Lax or Strict. Include it if the site requires it.
• Cross-domain: Can't share cookies between unrelated domains.
'''

# Real-World Use Case: Auto-Login to a Site
from selenium import webdriver
import json
import time

driver = webdriver.Chrome()

# First time: Log in manually, then save
# driver.get("https://example.com/login")
# ... manual login ...
# time.sleep(20)  # Wait until logged in
# cookies = driver.get_cookies()
# json.dump(cookies, open("session.json", "w"))

# Next runs: Load instantly
driver.get("https://example.com")
with open("session.json") as f:
    for cookie in json.load(f):
        driver.add_cookie(cookie)

driver.get("https://example.com/dashboard")  # Should be logged in!