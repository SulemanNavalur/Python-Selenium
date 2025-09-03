



from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

# driver.get("https://sso.teachable.com/secure/9521/identity/sign_up/otp?wizard_id=R8Af-6p2PHMwZZT1jz24pkvEu-UkZh8eBhJfTmTPPzyutBxzyvVK7elL-rCAcAKgynn5csBxT6Y7AD__L79UHA")

# #ID XPATH CSSSelector Classname name linktext
# driver.find_element(By.ID, "name").send_keys("Ab Cd")
# driver.find_element(By.ID, "email").send_keys("abcd@gmail.com")
# driver.find_element(By.NAME, "allowMarketingEmails").click()


# driver.get("https://community.snowflake.com/s/login/")

# # XPATH

# driver.find_element(By.XPATH, "//input[@type='text']").send_keys("abcd@gmail.com")
# driver.find_element(By.XPATH, "//input[@type='password']").send_keys("AbCd")
# driver.find_element(By.XPATH, "//button[@type='submit']").click()

driver.get("http://www.rahulshettyacademy.com/angularpractice/")

driver.find_element(By.NAME, "email").send_keys("hello@gmail.com")
driver.find_element(By.ID, "exampleInputPassword1").send_keys("123456")
driver.find_element(By.ID, "exampleCheck1").click()

# XPATH - //tagname[@attribute='value'] -> //input[@type'submit']
# CSS - tagname[attribute'value'] -> //input[@type'submit']
driver.find_element(By.CSS_SELECTOR, "input.form-control").send_keys("Rahul")
driver.find_element(By.CSS_SELECTOR, "#inlineRadio1").click()
driver.find_element(By.XPATH,"//input[@value='Submit']").click()
message = driver.find_element(By.CLASS_NAME, "alert-success").text
print(message)
assert "Success" in message

driver.find_element(By.XPATH,"(//input[@type='text'])[3]").send_keys("helloagain")
driver.find_element(By.XPATH,"(//input[@type='text'])[3]").clear()
