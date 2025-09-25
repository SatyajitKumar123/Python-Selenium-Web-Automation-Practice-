from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

path = path = r"C:\Users\Satya\.cache\selenium\chromedriver\win64\140.0.7339.185\chromedriver.exe"
service = Service(executable_path=path)
driver = webdriver.Chrome(service=service)

# driver.get("https://www.saucedemo.com/")

login_url = "https://www.saucedemo.com/"
driver.get(login_url)
driver.maximize_window()

username = "standard_user"
password = "secret_sauce"

username_field = driver.find_element(By.ID, value="user-name")
passoword_field = driver.find_element(By.ID, value="password")

username_field.send_keys(username)
passoword_field.send_keys(password)

login_button = driver.find_element(By.ID, value="login-button")
assert not login_button.get_attribute("disabled")
login_button.click()

success_element = driver.find_element(By.CSS_SELECTOR, value=".title")
assert success_element.text == "Products"

time.sleep(10)