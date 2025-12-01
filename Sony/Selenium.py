import select

from selenium import webdriver
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from time import sleep
driver =webdriver.Chrome()

# driver.get("https://www.amazon.in/s?k=one+plus5g+phone&qid=1763546538&rnid=1318502031&ref=sr_nr_p_36_0_0&low-price=&high-price=")
# sleep(3)
# driver.maximize_window()
# # ele1 =driver.find_element(By.XPATH,'(//div[@class="RangeSlider-module__control_AWrpPZQIku8BMPFj0X10"])[3]')
# # ele2 =driver.find_element(By.XPATH,'(//div[@class="RangeSlider-module__control_AWrpPZQIku8BMPFj0X10"])[4]')
# # ele_size =driver.find_element(By.CLASS_NAME,"RangeSlider-module__innerRail_wVwEU9CXxXuaTzpf8Luh")
# one_plus =driver.find_element(By.XPATH,'//input[@aria-valuenow="168"]')
# # print(ele_size.size)
# action =ActionChains(driver)
# action.scroll_to_element(one_plus)
# sleep(5)
# action.click_and_hold(one_plus).move_by_offset(0,0).release().perform()
# # action.move_to_element_with_offset(ele1,60,0)
# # action.drag_and_drop_by_offset(ele1,-60,0).perform()
# # action.drag_and_drop(ele1,ele2).perform()
# # action.move_to_element(ele2).release()
# sleep(15)

#################################################################################################
#
# driver.get("https://testautomationpractice.blogspot.com/")
# name = driver.find_elements(By.XPATH,"(//div[@class='widget-content'])[4]//tr/td[1]")
# name_lis = [i.text for i in name]
# print(name_lis)
#
# header = driver.find_elements(By.XPATH,"(//div[@class='widget-content'])[4]//tr/th")
# header_lis = [i.text for i in header]
# print(header_lis)
#
# data = driver.find_elements(By.XPATH,"(//div[@class='widget-content'])[4]//tr/td")
# data_lis = [i.text for i in data]
# print(data_lis)
#
# # name = 'Internet Explorer'
# # new_xpath = driver.find_element(By.XPATH,f"//td[contains(text(),'{name}')]/following-sibling::td[contains(text(),'MB/s')]")
# # print(new_xpath.text)
# # dynamic_Button = driver.find_element(By.XPATH,'//button[@onclick="toggleButton(this)"]')
# # dynamic_Button.click()
# # print(dynamic_Button.text)
#
#
# d={}
# action =ActionChains(driver)
# action.scroll_to_element(header[0])
# #
# # sleep(3)
# # # for i in zip(header,name,data):
# for i in range(len(header_lis)):
#     if header_lis[i]=="Memory (MB)":
#         for j in range(len(name_lis)):
#             if name_lis[j]=="Chrome":
#                 d.update({name_lis[j]:data_lis[i]})
# print(d)
# #

#######################################################################################################

# driver.get("https://testautomationpractice.blogspot.com/")
# name = driver.find_elements(By.XPATH,"//table[@id='productTable']//tr/td[2]")
# name_lis = [i.text for i in name]
# print(name_lis)
#
# header = driver.find_elements(By.XPATH,"//table[@id='productTable']//tr/th")
# header_lis = [i.text for i in header]
# print(header_lis)
#
# price =driver.find_elements(By.XPATH,"//table[@id='productTable']//tr/td[3]")
# price_flot =0
# # for price_lis in price:
# #     # if price_lis.text
# #     price_flot =float(price_lis.text.replace("$",""))
# #     print(price_flot)
#
# check_box =driver.find_elements(By.XPATH,"//table[@id='productTable']//tr/td/input")
# # check_lis = [i.text for i in check_box]
# # print(check_lis)
#
# pages = driver.find_elements(By.XPATH,"//ul[@class ='pagination']//li")
# pages_lis = [i.text for i in pages]
# print(pages_lis)
# action =ActionChains(driver)
# action.scroll_to_element(pages[0])
#
# d ={}
# for i in range(len(pages)):
#     sleep(2)
#     pages[i].click()
#
#     name = driver.find_elements(By.XPATH, "//table[@id='productTable']//tr/td[2]")
#     price = driver.find_elements(By.XPATH, "//table[@id='productTable']//tr/td[3]")
#     check_box_rahul = driver.find_elements(By.XPATH, "//table[@id='productTable']//tr/td/input")
#
#     for j in range(len(name)):
#         if float(price[j].text[1:])>10.0:
#             check_box_rahul[j].click()
#             d[name[j].text]=price[j].text
#         # sleep(2)
# print(d)

#################################################################################################

from selenium.webdriver.support import relative_locator
from selenium.webdriver.support.ui import Select

driver.get("https://testautomationpractice.blogspot.com/")

# first_3 = driver.find_elements(By.XPATH,'//div[@class="form-group"]//input[@class ="form-control"]')
# # print(inputs[0].get_attribute("id"))
# for ele in first_3:
#     if ele.get_attribute("placeholder")=="Enter Name":
#         ele.send_keys("G Venkatesh")
#     if ele.get_attribute("placeholder")=="Enter EMail":
#         ele.send_keys("venkatesh@gmail.com")
#     if ele.get_attribute("placeholder")=="Enter Phone":
#         ele.send_keys("8886335682")
#
# address =driver.find_element(By.XPATH,'(//div[@class="form-group"])[2]//textarea')
# driver.execute_script("arguments[0].value='banglore,karnataka,india'",address)
#
# gender =driver.find_elements(By.XPATH,'(//div[@class="form-group"])[3]//div/input')
# for ele in gender:
#     # print(ele.get_attribute("id"))
#     if ele.get_attribute("id")=="male":
#         ele.click()
#
# days = driver.find_elements(By.XPATH,'(//div[@class="form-group"])[4]/div/input')
# selected_days=['sunday','monday','saturday','wednesday']
# for ele in days:
#     # print(ele.get_attribute("id"))
#     if ele.get_attribute("id") in selected_days:
#         ele.click()
#
# country =driver.find_elements(By.XPATH,'//select[@id ="country"]/option')
# for ele in country:
#     # print(ele.text)
#     if ele.get_attribute("value") == "india":
#         ele.click()
#
# color = driver.find_element(By.XPATH, '//select[@id ="colors"]')
# # colors = driver.find_elements(By.XPATH, '//select[@id ="colors"]/option')
# select = Select(color)
# all_options =select.options
# total_length =len(all_options)
#
# for i in all_options:
#     if len(i.text)>3:
#         select.select_by_visible_text(i.text)
#         # print(i.text)
#
# sorted_list =driver.find_element(By.XPATH,'//select[@id ="animals"]')
# sorted_names =driver.find_elements(By.XPATH,'//select[@id ="animals"]/option')
# select =Select(sorted_list)
# all_name =select.options
# sorted =[i.text for i in all_name]
# for i in range(len(all_name)):
#     for ele in sorted_names:
#         if ele.text == sorted[i]:
#             select.select_by_index(i)
#             # print(ele.text)
#
# date_picker = driver.find_elements(By.XPATH,'//p//input[@type ="text"]')
# for ele in date_picker:
#     if ele.get_attribute("id") =="datepicker":
#         ele.send_keys("03/30/2000",Keys.ENTER)
#     elif ele.get_attribute("id") =="txtDate":
#         ele.send_keys("03/30/1996",Keys.ENTER)



# prev = driver.find_element(By.XPATH,'//div/a[@class="ui-datepicker-prev ui-corner-all"]')
# next = driver.find_element(By.XPATH,'//div/a[@class ="ui-datepicker-next ui-corner-all"]')
# month =driver.find_element(By.XPATH,'//div/span[@class="ui-datepicker-month"]')
# year =driver.find_element(By.XPATH,'//div/span[@class="ui-datepicker-year"]')
# date =driver.find_elements(By.XPATH,'//div/table[@class="ui-datepicker-calendar"]//tbody/tr/td/a')
# prev = driver.find_element(By.XPATH, '//div//span[text() ="Prev"]')
# next = driver.find_element(By.XPATH, '//div//span[text() ="Next"]')
# print(prev.text," jnq ",next.text)
# while True:
#     month = driver.find_element(By.XPATH, '//div/span[@class="ui-datepicker-month"]').text
#     year = driver.find_element(By.XPATH, '//div/span[@class="ui-datepicker-year"]').text
#
#     if year =="2026" and month =="March":
#         break
#
#     driver.find_element(By.XPATH, '//a[@class="ui-datepicker-next ui-corner-all"]').click()
#
#
# for j in date:
#     if j.text == "15":
#         j.click()
#
#
# # for i in range(len(date)-1):
# #     next.click()
# #     if year.text =="2026":
# #         next.click()
# #         if month.text =="March":
# #             print("hello")
# # for j in date:
# #     if j.text == "15":
# #         driver.find_element(By.XPATH,'//div/table[@class="ui-datepicker-calendar"]//tbody/tr/td/a[@text() ="{j}"]')
#
#
#
# sleep(5)

















