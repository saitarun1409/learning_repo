import by
from selenium.webdriver.common import by
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support import expected_conditions as EC

from basefile.basePages import BasePage
from utils import config



class Products_List(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    add_to_cart = (By.ID, 'add-to-cart-sauce-labs-backpack')

    product_names = (By.CLASS_NAME, "inventory_item_name")
    list_price = (By.CLASS_NAME, "inventory_item_price")
    cart_number = (By.CLASS_NAME, "shopping_cart_badge")

    filter_sort = (By.CLASS_NAME, "product_sort_container")

    def selecting_product(self):
        self.click_button(self.add_to_cart)

    def check_products(self):
        return self.get_all_texts(self.product_names)

    def check_prices(self):
        price_text = self.get_all_texts(self.list_price)
        return [float(p.replace("$", "")) for p in price_text]

    def cart_num(self):
        return self.get_num(self.cart_number)

    def sorting_filter(self, value):
        dropdown = self.wait.until(
            EC.visibility_of_element_located(self.filter_sort)
        )
        Select(dropdown).select_by_value(value)


    # def sorting_products_l_h(self):
    #     self.click_button(self.low_to_high)
    #
    # def sorting_products_h_l(self):
    #     self.click_button(self.high_to_low)
    #
    #
    # def sorting_products_a_z(self):
    #     self.click_button(self.a_to_z)
    #
    # def sorting_products_z_a(self):
    #     self.click_button(self.z_to_a)








