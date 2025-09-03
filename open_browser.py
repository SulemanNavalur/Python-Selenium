
import time
from selenium import webdriver

#driver = webdriver.Chrome()
driver = webdriver.Firefox()

driver.get("https://amazon.com")
driver.maximize_window()
print(driver.title)
print(driver.current_url)


#time.sleep(5)