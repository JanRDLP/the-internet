# Test the internet's End to End

## Description

Automated login tests for The Internet Herokuapp, validating locators, methods, 
and test cases to ensure correct behavior. Only tomsmith with SuperSecretPassword! 
is accepted; all other inputs are rejected as expected.

## Technologies and Techniques Used

- **Python** - Main programming language  
- **pytest** - Testing framework  
- **Selenium WebDriver**  
- **End-to-End Automated Testing**  
- **UI Testing** - User interface validation  
- **Web Element Validation**  
- **Locators** - ID, CLASS_NAME, CSS_SELECTOR, XPATH  
- **WebDriverWait** with Expected Conditions  
- **Custom Explicit Waits** using lambda functions  
- **Presence and Visibility Checks for Elements**
- **Structured Test Cases**  
- **PyCharm**  
- **Git/GitHub** - Version control  

## Installation and Execution

You need to have the following imports available in your environment:

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
import data
from methods import Internet

The project is organized:

- data.py - URL, username and password information.
- methods.py - You can find the Locators and the Methods to be needed for tests.
- test_the_internet.py - It's all about the last set up to do the testing.

The only thing you need to do to run them is go to the test section, locate the test you want to execute, 
and click **Run** on the left side of the `def` line.

## Licence

PyCharm