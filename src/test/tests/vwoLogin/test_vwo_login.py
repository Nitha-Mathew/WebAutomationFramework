# Assertions and use the Page Object class
import pytest
# Webdriver Start
# User Interaction + Assertions
# Close Webdriver


from selenium import webdriver
from src.test.constants.constants import Constants
from src.test.pageObjects.vwo.loginPage import LoginPage
from src.test.pageObjects.vwo.dashboardPage import DashboardPage
from dotenv import load_dotenv
import os
from src.test.Utils.utils import *


@pytest.fixture
def setup():
    load_dotenv()
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(Constants().app_url())
    return driver



@pytest.mark.negative
def test_vwo_login_negative(setup):
    driver = setup
    login_page = loginPage(driver)
    login_page.login_to_vwo(
        usr=os.getenv("INVALID_USERNAME"),
        pwd=os.getenv("INVALID_PASSWORD")
    )
    error_msg_element_text = login_page.get_error_message_as_text()
    take_screen_shot(driver=driver, name="test_vwo_login_negative")
    assert error_msg_element_text == os.getenv("error_message_expected")



@pytest.mark.positive
def test_vwo_login_positive(setup):
    driver = setup
    login_page = loginPage(driver=driver)
    login_page.login_to_vwo(usr=os.getenv("USERNAME"), pwd=os.getenv("PASSWORD"))
    dashboard_page = DashboardPage(driver=driver)
    user_name = dashboard_page.user_logged_in_text()
    take_screen_shot(driver=driver, name="test_vwo_login_positive")
    assert os.getenv("USERNAME_LOGGED_IN") == user_name