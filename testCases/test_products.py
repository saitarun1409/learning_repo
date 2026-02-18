from pages.list_of_products import Products_List
from utils import config



class TestProduct:
    def test_check_product(self,driver,login_page):
        # prod=login_page(driver)
        product = Products_List(driver)
        product.selecting_product()
        product_text = product.check_product()
        expected_prod = "Sauce Labs Bolt T-Shirt"

        assert product_text == expected_prod


    def test_check_prices(self,driver,login_page):
        product = Products_List(driver)
        price_list = product.check_prices()
        print(price_list)
        for price in price_list:
            if price == None:

                raise Exception("Custom error message")
            else:
                print(price)
                continue

    def test_check_cart(self,driver,login_page):
        product = Products_List(driver)
        product.selecting_product()
        count = product.cart_num()
        expected_count = 1
        print(f"count of cart: {count}")

        assert count == expected_count, f"Expected Count of '{expected_count}' but got '{count}'"
        # prod_check =

    # def test_sort_products(self,driver,login_page):
        # product = Products_List(driver)
        # product.sorting_products_a_z() #sort
        # sort = product.check_products() #
        # expected_products= sorted(sort)
        # print(sort)
        # print(expected_products)

    def test_sort_products(self, driver, login_page):

        product = Products_List(driver)

        # Perform sorting action
        product.sorting_filter("az")
        # prods = product.check_products()
        # Now fetch product names
        ui_products = product.check_products()

        print(ui_products)
        normal_prod = sorted(ui_products)

        assert ui_products == normal_prod

        product.sorting_filter("za")
        # prods = product.check_products()
        # Now fetch product names
        ui_products = product.check_products()

        print(ui_products)
        reverse_prod = sorted(ui_products, reverse=True)

        assert ui_products == reverse_prod

        product.sorting_filter("hilo")
        # prods = product.check_products()
        # Now fetch product names
        ui_products = product.check_prices()

        print(ui_products)
        hilo_prod = sorted(ui_products, reverse= True)


        assert ui_products == hilo_prod

        product.sorting_filter("lohi")
        # prods = product.check_products()
        # Now fetch product names
        ui_products = product.check_prices()

        print(ui_products)

        lohi_prod = sorted(ui_products)

        assert ui_products == lohi_prod





        # assert ui_products == sorted(ui_products)

