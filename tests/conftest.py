from datetime import datetime
import logging
import os
from os.path import exists
from pathlib import Path
from time import sleep

import colorlog
import  pytest
import pytest_html
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait

@pytest.fixture(scope="function",autouse=True)
def driver():
    driver =webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver

@pytest.fixture(scope="function",autouse=True)
def base_url():
    return "https://www.brikoven.com/"

@pytest.fixture(scope="session", autouse=True)
def set_log(request):
    timestamp =datetime.now().strftime("%d_%m_%Y_%H_%M_%S")
    log_folder =f"log_{timestamp}"
    log_file = f"logs_{timestamp}.logs"
    project_root =request.config.rootpath
    log_dir =project_root / 'logs' / log_folder
    log_dir.mkdir(parents=True,exist_ok =True)
    log_file_path =log_dir/log_file

    logger =logging.getLogger()
    logger.setLevel(logging.INFO)

    if logger.hasHandlers():
        logger.handlers.clear()

    # log_format = '%(asctime)s - %(filename)s:[%(lineno)d] - %(levelname)s - %(name)s - %(message)s'
    log_format = '%(asctime)s - %(filename)s:[%(lineno)d] - [%(levelname)s] - %(message)s'
    fh = logging.FileHandler(log_file_path)
    fh.setLevel(logging.INFO)
    fh.setFormatter(logging.Formatter(log_format))
    logger.addHandler(fh)

    console_handler = colorlog.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_formatter = colorlog.ColoredFormatter(
        '%(log_color)s' + log_format,
        log_colors={
            'DEBUG': 'cyan', 'INFO': 'green', 'WARNING': 'yellow',
            'ERROR': 'red', 'CRITICAL': 'bold_red',
        }
    )
    console_handler.setFormatter(console_formatter)
    logger.addHandler(console_handler)
    logger.info(f"test run started. logging to {log_file_path}")
    yield
    logger.info(f"test run finished")

def pytest_configure(config):
    """Dynamically sets absolute paths for report directories to avoid CWD issues."""
    if config.getoption("--alluredir"):
        allure_dir = Path(config.getoption("--alluredir"))
        if not allure_dir.is_absolute():
            config.option.allure_report_dir = Path(config.rootpath) / allure_dir

##----Screenshot Hook---
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Takes screenshot on test failure."""

    outcome = yield
    report=outcome.get_result()

    logger=logging.getLogger(__name__)  #Get Logger instance

    # Check if the test "call" phase failed and if the 'driver' fixture was used
    if report.when == 'call' and report.failed and 'driver' in item.fixturenames:
        logger.error(f"Test {item.name} failed due to an error. Taking a screenshot...")

        try:
            # Get the driver instance
            driver=item.funcargs["driver"]

            # Create screenshot directory if needed
            screenshot_dir=os.path.abspath("./reports/screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)

            #Create unique filename
            timestamp=datetime.now().strftime("%Y%m%d_%H%M%S")
            test_name=item.name #Get the name of the test function
            safe_test_name="".join(c if c.isalnum() else "_" for c in test_name) # Sanitize name
            filename=os.path.join(screenshot_dir, f"{safe_test_name}_{timestamp}_fail.png")

            if driver:
                driver.save_screenshot(filename)
                logger.info(f"Screenshot saved to {filename}")
            else:
                logger.warning("Driver object not available for Screenshot")

        except Exception as e:
            logger.error(f"Error taking screenshot: {e}")