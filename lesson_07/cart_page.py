from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class CartPage:
    CHECKOUT_BUTTON = (By.CSS_SELECTOR, "#checkout")
    ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_item_names(self):
        self.wait.until(EC.presence_of_element_located(self.CHECKOUT_BUTTON))
        elements = self.driver.find_elements(*self.ITEM_NAMES)
        return [element.text for element in elements]

    def click_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.CHECKOUT_BUTTON))
        self.driver.find_element(*self.CHECKOUT_BUTTON).click()
