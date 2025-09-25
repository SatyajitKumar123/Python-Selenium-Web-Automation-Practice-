from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

path = r"C:\Users\Satya\.cache\selenium\chromedriver\win64\140.0.7339.185\chromedriver.exe"
service = Service(executable_path=path)
driver = webdriver.Chrome(service=service)
driver.maximize_window()
url = "https://the-internet.herokuapp.com/dropdown"
driver.get(url)

dropdown_element = driver.find_element(By.ID, value="dropdown")
select = Select(dropdown_element)
# option_count = len(select.options)

# expected_count = 3
# if option_count == expected_count:
#     print("Test case passed. Count is correct")
# else:
#     print("Test case failed. Count is incorrect")

# select.select_by_visible_text("Option 1")
# select.select_by_index(0)
# select.select_by_value("2")

target_value = "Option 3"
for option in select.options:
    if option.text == target_value:
        option.click()
        print(f"Selected Option is {target_value}")
        break
    else:
        print(f"Option '{target_value}' not found")

time.sleep(5)

