from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions 
from locators import locators

BASE_URL = "https://qa-desk.stand.praktikum-services.ru/"

class TestRegistration:
    def open_registration_page(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*locators.LOGIN_REG_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.NO_ACCOUNT_BUTTON)).click()

    def test_valid_registration(self, driver, random_email):
        self.open_registration_page(driver)
        driver.find_element(*locators.EMAIL_INPUT).send_keys(random_email)
        driver.find_element(*locators.PASSWORD_INPUT).send_keys("Password123!")
        driver.find_element(*locators.CONFIRM_PASSWORD_INPUT).send_keys("Password123!")
        driver.find_element(*locators.CREATE_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.USER_AVATAR))
        assert driver.find_element(*locators.USER_NAME).is_displayed()

    def test_invalid_email_registration(self, driver):
        self.open_registration_page(driver)
        driver.find_element(*locators.EMAIL_INPUT).send_keys("incorrectEmail")
        driver.find_element(*locators.PASSWORD_INPUT).send_keys("Password123!")
        driver.find_element(*locators.CONFIRM_PASSWORD_INPUT).send_keys("Password123!")
        driver.find_element(*locators.CREATE_ACCOUNT_BUTTON).click()
        error = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.ERROR_MESSAGE))
        assert error.is_displayed()

        red_color = "rgb(255, 105, 114)"

        email_field = driver.find_element(*locators.ERROR_EMAIL_INPUT)
        password_field = driver.find_element(*locators.ERROR_PASSWORD_INPUT)
        confirm_password_field = driver.find_element(*locators.ERROR_CONFIRM_PASSWORD_INPUT)

        for field, name in [
            (email_field, "Email"),
            (password_field, "Пароль"),
            (confirm_password_field, "Повторите пароль"),
        ]:
            border_color = field.value_of_css_property("border-color")
            assert border_color == red_color

    def test_existing_user_registration(self, driver):
        self.open_registration_page(driver)
        driver.find_element(*locators.EMAIL_INPUT).send_keys("test@ya.ru")
        driver.find_element(*locators.PASSWORD_INPUT).send_keys("12345")
        driver.find_element(*locators.CONFIRM_PASSWORD_INPUT).send_keys("12345")
        driver.find_element(*locators.CREATE_ACCOUNT_BUTTON).click()
        error = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.ERROR_MESSAGE))
        assert error.is_displayed()

        red_color = "rgb(255, 105, 114)"

        email_field = driver.find_element(*locators.ERROR_EMAIL_INPUT)
        password_field = driver.find_element(*locators.ERROR_PASSWORD_INPUT)
        confirm_password_field = driver.find_element(*locators.ERROR_CONFIRM_PASSWORD_INPUT)

        for field, name in [
            (email_field, "Email"),
            (password_field, "Пароль"),
            (confirm_password_field, "Повторите пароль"),
        ]:
            border_color = field.value_of_css_property("border-color")
            assert border_color == red_color
