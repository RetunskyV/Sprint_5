from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from locators.locators import MainPageLocators, AuthPageLocators, AdPageLocators


def close_modal_if_present(driver):
    try:
        WebDriverWait(driver, 3).until(
            EC.element_to_be_clickable(MainPageLocators.CLOSE_MODAL_BUTTON)
        ).click()
    except TimeoutException:
        pass


def login(driver):
    wait = WebDriverWait(driver, 20)

    close_modal_if_present(driver)

    login_btn = wait.until(
        EC.presence_of_element_located(MainPageLocators.LOGIN_BUTTON)
    )
    driver.execute_script("arguments[0].click();", login_btn)

    wait.until(
        EC.visibility_of_element_located(AuthPageLocators.LOGIN_MODAL)
    )

    driver.find_element(*AuthPageLocators.EMAIL_INPUT).send_keys("pochta111@pochta.ru")
    driver.find_element(*AuthPageLocators.PASSWORD_INPUT).send_keys("password123")

    submit = wait.until(
        EC.visibility_of_element_located(AuthPageLocators.LOGIN_SUBMIT_BUTTON)
    )
    driver.execute_script("arguments[0].click();", submit)

    wait.until(
        EC.visibility_of_element_located(MainPageLocators.PROFILE_BUTTON)
    )


class TestAds:

    def test_create_ad_unauthorized(self, driver):
        wait = WebDriverWait(driver, 15)

        driver.get("https://qa-desk.stand.praktikum-services.ru/")

        close_modal_if_present(driver)

        create_btn = wait.until(
            EC.presence_of_element_located(MainPageLocators.CREATE_AD_BUTTON)
        )
        driver.execute_script("arguments[0].click();", create_btn)

        modal = wait.until(
            EC.visibility_of_element_located(AdPageLocators.UNAUTHORIZED_MODAL)
        )

        assert modal.is_displayed()

    def test_create_ad_authorized(self, driver):
        wait = WebDriverWait(driver, 20)

        driver.get("https://qa-desk.stand.praktikum-services.ru/")

        login(driver)

        close_modal_if_present(driver)

        create_btn = wait.until(
            EC.presence_of_element_located(MainPageLocators.CREATE_AD_BUTTON)
        )
        driver.execute_script("arguments[0].click();", create_btn)

        wait.until(
            EC.visibility_of_element_located(AdPageLocators.NAME_INPUT)
        )

        driver.find_element(*AdPageLocators.NAME_INPUT).send_keys("Test Ad")

        desc = wait.until(
            EC.presence_of_element_located(AdPageLocators.DESCRIPTION_INPUT)
        )
        driver.execute_script("arguments[0].value='Description';", desc)

        driver.find_element(*AdPageLocators.PRICE_INPUT).send_keys("1000")

        category = wait.until(
            EC.element_to_be_clickable(AdPageLocators.CATEGORY_SELECT)
        )
        category.click()

        options = wait.until(
            EC.presence_of_all_elements_located(AdPageLocators.DROPDOWN_OPTIONS)
        )
        driver.execute_script("arguments[0].click();", options[0])

        city = wait.until(
            EC.element_to_be_clickable(AdPageLocators.CITY_SELECT)
        )
        city.click()

        options = wait.until(
            EC.presence_of_all_elements_located(AdPageLocators.DROPDOWN_OPTIONS)
        )
        driver.execute_script("arguments[0].click();", options[0])

        wait.until(
            EC.element_to_be_clickable(AdPageLocators.CONDITION_NEW)
        ).click()

        old_ads = driver.find_elements(*AdPageLocators.ADS_CARDS)

        publish = wait.until(
            EC.visibility_of_element_located(AdPageLocators.PUBLISH_BUTTON)
        )
        driver.execute_script("arguments[0].click();", publish)

        wait.until(
            lambda d: len(d.find_elements(*AdPageLocators.ADS_CARDS)) != len(old_ads)
        )

        new_ads = driver.find_elements(*AdPageLocators.ADS_CARDS)

        assert len(new_ads) > 0