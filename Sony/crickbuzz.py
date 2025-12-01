from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
from time import sleep

# Live Match ,Verify live score,
# updates Live match available Open site → Open Live match
driver = webdriver.Chrome()
driver.get("https://www.cricbuzz.com/")
live_score =driver.find_element(By.XPATH,'//a[@title="Live Cricket Score"]')
live_score.click()
match =driver.find_element(By.XPATH,'//a[@title="South Africa vs India, 2nd Test "]/following-sibling::span//a[@title="Live Score"]')
match.click()
live_update =driver.find_element(By.XPATH,'(//div[@class="flex flex-row justify-between items-end"])[2]')
# print(live_update.text)
# sleep(10)
# print(live_update.text)
scorecard=driver.find_element(By.XPATH,"//a[text() ='Scorecard']")
scorecard.click()


batters =driver.find_elements(By.XPATH,'(//div[@id="scard-team-2-innings-2"]//div[@class="mb-2"])[6]//div/a[@class="text-cbTextLink hover:underline text-sm tb:text-xs wb:text-sm"]')
# action =ActionChains(driver)
# action.scroll_to_element(batters)
bowler =driver.find_elements(By.XPATH,'(//div[@id="scard-team-2-innings-2"]//div[@class="mb-2"])[7]//div/a[@class="text-cbTextLink hover:underline text-sm tb:text-xs wb:text-sm"]')
runs =driver.find_elements(By.XPATH,'(//div[@id="scard-team-2-innings-2"]//div[@class="mb-2"])[6]//div[@class="flex justify-center items-center font-bold text-sm  wb:text-sm"]')
bowlers_data =driver.find_elements(By.XPATH,'(//div[@id="scard-team-2-innings-2"]//div[@class="mb-2"])[7]//div[@class="flex justify-center items-center"]')
d={}
for i in zip(batters,runs):
    d[i[0].text]=i[1].text
print(d)
# sleep(5)
for i in bowlers_data:
    print(i.text)



