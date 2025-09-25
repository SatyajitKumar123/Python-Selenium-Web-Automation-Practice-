from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time

path = r"C:\Users\Satya\.cache\selenium\chromedriver\win64\140.0.7339.185\chromedriver.exe"
service = Service(executable_path=path)
driver = webdriver.Chrome(service=service)

driver.get("http://selenium.dev/")

driver.maximize_window()

title = driver.title
print(title)
assert "Selenium123" in title

