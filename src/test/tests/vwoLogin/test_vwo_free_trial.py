import pytest

from selenium import webdriver

# Assertions and use the Page Object class

# Webdriver Start
# User Interaction + Assertions
# Close Webdriver


from src.test.constants.constants import Constants
from src.test.pageObjects.vwo import loginPage
from src.test.pageObjects.vwo import freeTrialPage
from dotenv import load_dotenv
from src.test.Utils.utils import *

from src.test.Utils.utils import take_screen_shot


@pytest.fixture()
def setup():
    load_dotenv()
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(Constants().app_url())
    return driver



@pytest.mark.negative
def test_vwo_ft_negative(setup):
    driver = setup
    login_page = loginPage(driver=driver)
    login_page.free_trial_button_click()
    take_screen_shot(driver=driver, name="test_vwo_ft_negative")
    free_trial_page = freeTrialPage(driver=driver)
    free_trial_page.enter_free_trial_details_invalid("admin")
    error_msg_text = free_trial_page.get_error_message_text()
    assert error_msg_text == "The email address you entered is incorrect."