from _pytest.config import Config
from selenium.webdriver.common import by
from selenium.webdriver.common.by import By

from basefile.basePages import BasePage
from utils import config
from utils.config import VALID_PASSWORD


class LoginPage (BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # self.driver = driver1

    userName = (By.XPATH,'//input[@name="user-name"]')
    password = (By.XPATH,'//input[@name="password"]')
    sign_in_button = (By.XPATH,'//input[@name="login-button"]')
    error_msg = (By.XPATH,'//h3[@data-test="error"]')


    def open_url(self):
        self.driver.get(config.URL)
    def user(self, username):
        self.type(self.userName,username)

    def psw(self, password):
        self.type(self.password,password)
    def button_click(self):
        self.click_button(self.sign_in_button)

    def error(self):
        error_text = self.gettext(self.error_msg)
        return error_text

    # def login(self):










