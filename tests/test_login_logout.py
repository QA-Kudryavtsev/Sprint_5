from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions 
from locators import locators

BASE_URL = "https://qa-desk.stand.praktikum-services.ru/"

class TestLoginLogout:
    def open_login_page(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*locators.LOGIN_REG_BUTTON).click()

    def test_login_valid_user(self, driver):
        self.open_login_page(driver)
        driver.find_element(*locators.EMAIL_INPUT).send_keys("testtest123@yandex.ru")
        driver.find_element(*locators.PASSWORD_INPUT).send_keys("12345")
        driver.find_element(*locators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.USER_AVATAR))
        assert driver.find_element(*locators.USER_NAME).is_displayed()


    def test_logout_user(self, driver):
        self.open_login_page(driver)
        driver.find_element(*locators.EMAIL_INPUT).send_keys("testtest123@yandex.ru")
        driver.find_element(*locators.PASSWORD_INPUT).send_keys("12345")
        driver.find_element(*locators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.USER_AVATAR))
        driver.find_element(*locators.LOGOUT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.LOGIN_REG_BUTTON))
        assert driver.find_element(*locators.LOGIN_REG_BUTTON).is_displayed()
        