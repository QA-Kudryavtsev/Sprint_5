from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions 
from locators import locators

BASE_URL = "https://qa-desk.stand.praktikum-services.ru/"

class TestAdd:
    def test_create_ad_unauthorized(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*locators.PLACE_AD_BUTTON).click()
        modal = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.MODAL_TITLE))
        assert modal.is_displayed()

    def test_create_ad_authorized(self, driver):
        driver.get(BASE_URL)
        driver.find_element(*locators.LOGIN_REG_BUTTON).click()
        driver.find_element(*locators.EMAIL_INPUT).send_keys("testtesttest@yandex.ru")
        driver.find_element(*locators.PASSWORD_INPUT).send_keys("Tei8zahb")
        driver.find_element(*locators.LOGIN_BUTTON).click()
        WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.USER_AVATAR))
        driver.get(f"{BASE_URL}create-lisiting")
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(locators.TITLE_INPUT))
        driver.find_element(*locators.TITLE_INPUT).send_keys("Смартфон")
        driver.find_element(*locators.DESCRIPTION_INPUT).send_keys("APPLE")
        driver.find_element(*locators.PRICE_INPUT).send_keys("65000")
        driver.find_element(*locators.CATEGORY_DROPDOWN).click()
        driver.find_element(*locators.CATEGORY_ADD).click()
        driver.find_element(*locators.CITY_DROPDOWN).click()
        driver.find_element(*locators.CITY_ADD).click()
        driver.find_element(*locators.CONDITION_NEW).click()
        driver.find_element(*locators.PUBLISH_BUTTON).click()

        driver.get(f"{BASE_URL}profile")
        ad = WebDriverWait(driver, 10).until(expected_conditions.visibility_of_element_located(locators.AD_TITLE))
        assert ad.is_displayed()
