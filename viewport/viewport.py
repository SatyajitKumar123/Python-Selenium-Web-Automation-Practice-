from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

path = r"C:\Users\Satya\.cache\selenium\chromedriver\win64\140.0.7339.185\chromedriver.exe"
service = Service(executable_path=path)
driver = webdriver.Chrome(service=service)

viewports = [(1024,768),(768,1024),(375,667), (414,896)]

driver.get("https://www.google.com")

try:
    for width,height in viewports:
        driver.set_window_size(width,height)
        time.sleep(3)
finally:
    driver.close()