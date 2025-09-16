import allure
from allure_commons.types import AttachmentType
from pages.home_page import Home_page


class Test_Home_Page():
    # def __init__(self):
    #     self.logger =get_logger()
    @allure.step("navigating to url")
    def test_HomePage(self,driver,base_url):
        driver.get(base_url)
        assert base_url=='https://www.brikoven.com/'
        with allure.step("driver initialized"):
            homepg =Home_page(driver)
        # self.logger.info("driver initialized ")
            title =homepg.get_title()
            print(title)
        with allure.step("Entered Email"):
            homepg.enter_email("venkatesh123@gmail.com")
        with allure.step("screenshot is taken"):
            allure.attach(driver.get_screenshot_as_png(),
                          name ="Entered_data",
                          attachment_type=AttachmentType.PNG)
            assert "Brik Oven - Crafting More Than Pizza - Building a Community Around Fresh, Local Goodness 🍕🌱" ==homepg.get_title_()
        with allure.step("clicking submit button"):
            homepg.click_submit()
        with allure.step("getting text"):
            homepg.Thank_you_text_()
