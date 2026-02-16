from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver1):
        self.driver = driver1
        self.wait = WebDriverWait(driver1, 30)

    def click(self,locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator,text):
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(text)

    def gettext(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text
