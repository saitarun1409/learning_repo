from selenium import webdriver
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def click_button(self,locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator,text):
        self.wait.until(EC.visibility_of_element_located(locator)).send_keys(text)

    def gettext(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def get_num(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator)).text
        return int(element)

    def get_all_texts(self, locator):
        elements = self.driver.find_elements(*locator)
        return [el.text for el in elements]


