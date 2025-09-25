from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

path = r"C:\Users\Satya\.cache\selenium\chromedriver\win64\140.0.7339.185\chromedriver.exe"
service = Service(executable_path=path)
driver = webdriver.Chrome(service=service)

login_url = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"
driver.get(login_url)

## To maximise 
driver.maximize_window()

## To minimise
# driver.minimize_window()

## To fullscreen_window
# driver.fullscreen_window()
time.sleep(5)
driver.find_element(By.CSS_SELECTOR, value=".oxd-text.oxd-text--p.orangehrm-login-forgot-header").click()

time.sleep(5)
driver.back()

time.sleep(5)
driver.forward()

time.sleep(5)
driver.refresh()

time.sleep(3)
driver.close()

