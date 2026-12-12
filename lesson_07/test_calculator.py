from selenium import webdriver

from lesson_07.calculator_page import CalculatorPage


def test_slow_calculator():
    driver = webdriver.Chrome()
    driver.maximize_window()
    try:
        page = CalculatorPage(driver)
        page.open()
        page.set_delay(45)
        page.press("7", "+", "8", "=")
        page.wait_for_result("15", 50)
        result = page.get_result()
    finally:
        driver.quit()

    assert result == "15"
