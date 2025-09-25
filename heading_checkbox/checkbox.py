from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

path = r"C:\Users\Satya\.cache\selenium\chromedriver\win64\140.0.7339.185\chromedriver.exe"
service = Service(executable_path=path)
driver = webdriver.Chrome(service=service)

driver.get("https://fs8.formsite.com/MiHjl2/ietbavvtlf/index")
driver.maximize_window()

driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

# driver.find_element(By.XPATH, value="//label[normalize-space()='Monday']").click() ## It will check 
# time.sleep(3)
# driver.find_element(By.XPATH, value="//label[normalize-space()='Monday']").click() ## It will uncheck
# time.sleep(5)

## To check all the checkbox at once

checkboxes = driver.find_elements(By.XPATH, value="//input[@type='checkbox']")

for check in checkboxes[2::]:
    check.send_keys(Keys.SPACE)

checked_count = 0
for check in checkboxes[2::]:
    if check.is_selected():
        checked_count += 1

expected_count = 7
if checked_count == expected_count:
    print('Checkbox count verified')
else:
    print('Checkbox count mismatch')


time.sleep(5)

driver.close()