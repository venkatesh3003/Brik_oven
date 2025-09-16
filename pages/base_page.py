import logging

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from utils.logger import get_logger


# logger =logging.getLogger(__name__)
class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait =WebDriverWait(driver,20)
        self.logger = get_logger()

    def click(self,locater,):
        try:
            element =self.wait.until(EC.element_to_be_clickable(locater))
            self.logger.info(f"Element clicked successfully: {locater}")
            element.click()

        except:
            self.logger.error("Element is not Clickable")

    def send_keys(self,locator,text,clear_text=True):
        try :
            element =self.wait.until(EC.visibility_of_element_located(locator))
            if clear_text:
                element.clear()
                element.send_keys(text)
                self.logger.info(f"input sent successfully: {locator}")
        except:
            self.logger.error("Element is not located")

    def get_text(self,locator):
        try:
            element =self.wait.until(EC.visibility_of_element_located(locator))
            self.logger.info(f"Text is displayed successfully: {locator}")
            return element.text

        except:
            self.logger.error("Element is not located")

    def get_title(self):
        self.logger.info(f"Title displayed")
        return self.driver.title

    def is_visible(self,locator):
        try:
            element =self.wait.until(EC.visibility_of_element_located(locator))
            element.is_displayed()

        except:
            self.logger.error("Element is not Visible")
    def count_ele(self,locator):
        try:
            element =self.wait.until(EC.visibility_of_any_elements_located(locator))
            return len(element)
        except:
            self.logger.error("unable to located the Elements")

    






