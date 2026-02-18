import pytest
from selenium import webdriver

from pages.loginPage import LoginPage
from utils import config


@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()

    prefs = {"credentials_enable_service": False,
             "profile.password_manager_enabled": False}
    options.add_experimental_option("prefs", prefs)
    options.add_argument("start-maximized")
    options.add_argument("disable-extensions")
    driver = webdriver.Chrome()

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def login_page(driver):

    login = LoginPage(driver)
    login.open_url()
    login.user(config.VALID_USERNAME)
    login.psw(config.VALID_PASSWORD)
    login.button_click()
