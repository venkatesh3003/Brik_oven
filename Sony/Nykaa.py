from time import sleep

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver import ActionChains, Keys
#
# driver =webdriver.Chrome()
# wait = WebDriverWait(driver,10)
# driver.get("https://www.nykaa.com/")
# driver.maximize_window()
# assert "Nykaa Pink Friday Sale is Live! Get Best Deals on Beauty & Cosmetics Online" == driver.title
#
# text_field =wait.until(EC.visibility_of_element_located((By.XPATH,'//input[@name="search-suggestions-nykaa"]')))
# text_field.send_keys("lipstick",Keys.ENTER)
# assert "Shop The Best Lip Makeup From Top Rated Brands" == driver.title
#
# brand_titel = wait.until(EC.element_to_be_clickable((By.XPATH,'//div[@class="filter-open css-1gdff5r"]//span[text() ="Brand"]')))
# brand_titel.click()
# brand_names =driver.find_elements(By.XPATH,'//ul[@id="custom-scroll"]//span[@class ="title"]')
# checkBox = driver.find_elements(By.XPATH,'//ul[@id="custom-scroll"]//div[@class="control-indicator checkbox "]')
#
# names =["ALiX AViEN PARIS","Baked Beauty","By Terry"]
# for name in brand_names:
#     if name.text in names:
#         driver.execute_script("arguments[0].click();",name)
#
# count =driver.find_element(By.XPATH,'//span[@class="filter-count active"]')
# print(count.text)
# brand_titel.click()
#
# price_titel =wait.until(EC.element_to_be_clickable((By.XPATH,'//div[@class="filter-open css-1gdff5r"]//span[text() ="Price"]')))
# price_titel.click()
# amounts =driver.find_element(By.XPATH,'//div[@class="control-box css-9rrbqm"]//div/span[text() ="Rs. 1000 - Rs. 1999"]')
# amounts.click()
# # for i in amounts:
# #     if i.text =="Rs. 1000 - Rs. 1999":
# #         i.click()
# #         print(i.text)
#
# sleep(5)
