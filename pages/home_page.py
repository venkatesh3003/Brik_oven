import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
@allure.severity(allure.severity_level.MINOR)
class Home_page(BasePage):
    email_text_box =(By.XPATH,"//input[@name='email']")
    submit_button = (By.XPATH,"//button[@type='submit']")
    text_Thank_you= (By.CLASS_NAME,"form-submission-text")
    @allure.step("driver is initialized ")
    def __init__(self,driver):
        super().__init__(driver)

    @allure.step("Email entered Successfully")
    def enter_email(self,email):
        self.send_keys(self.email_text_box,email)
        self.logger.info("entered mail_id")

    @allure.step("Clicked submit Button")
    def click_submit(self):
        self.click(self.submit_button)

    @allure.step("Thank You Text Is Displayed")
    def Thank_you_text_(self):
        print(self.get_text(self.text_Thank_you))

    @allure.step("Printing the Title")
    def get_title_(self):
        return self.get_title()



