from pages.loginPage import LoginPage
from utils import config


class TestLogin:
    def test_valid_login(self,driver):
        login = LoginPage(driver)
        login.open_url()
        login.user(config.VALID_USERNAME)
        login.psw(config.VALID_PASSWORD)
        login.button_click()
        print(driver.current_url)

    def test_invalid_login(self,driver):
        login = LoginPage(driver)
        login.open_url()
        login.user(config.INVALID_USERNAME)
        login.psw(config.INVALID_PASSWORD)
        login.button_click()
        error_text = login.error()
        print(error_text)
        expected_error = "Epic sadface: Username and password do not match any user in this service"
        assert expected_error == error_text







