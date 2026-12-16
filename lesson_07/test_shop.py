from selenium import webdriver

from lesson_07.cart_page import CartPage
from lesson_07.checkout_page import CheckoutPage
from lesson_07.login_page import LoginPage
from lesson_07.main_page import MainPage


def test_shop_total():
    driver = webdriver.Firefox()
    driver.maximize_window()
    try:
        login_page = LoginPage(driver)
        login_page.open()
        login_page.login("standard_user", "secret_sauce")

        main_page = MainPage(driver)
        main_page.add_to_cart("sauce-labs-backpack")
        main_page.add_to_cart("sauce-labs-bolt-t-shirt")
        main_page.add_to_cart("sauce-labs-onesie")
        main_page.open_cart()

        cart_page = CartPage(driver)
        items = cart_page.get_item_names()
        cart_page.click_checkout()

        checkout_page = CheckoutPage(driver)
        checkout_page.fill_form("Руслан", "Каримов", "452120")
        checkout_page.click_continue()
        total = checkout_page.get_total()
    finally:
        driver.quit()

    assert len(items) == 3
    assert total == "$58.29"
