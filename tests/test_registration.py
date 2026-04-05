from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import MainPageLocators, AuthPageLocators
from helpers import generate_email


def close_modal_if_present(driver):
    try:
        driver.find_element(*MainPageLocators.CLOSE_MODAL_BUTTON).click()
    except:
        pass


class TestRegistration:

    def test_success_registration(self, driver):
        wait = WebDriverWait(driver, 20)

        driver.get("https://qa-desk.stand.praktikum-services.ru/")

        close_modal_if_present(driver)

        # открыть логин
        login_btn = wait.until(
            EC.presence_of_element_located(MainPageLocators.LOGIN_BUTTON)
        )
        driver.execute_script("arguments[0].click();", login_btn)

        # перейти к регистрации
        reg_btn = wait.until(
            EC.presence_of_element_located(AuthPageLocators.NO_ACCOUNT_BUTTON)
        )
        driver.execute_script("arguments[0].click();", reg_btn)

        email = generate_email()

        # заполнение формы
        wait.until(
            EC.visibility_of_element_located(AuthPageLocators.EMAIL_INPUT)
        ).send_keys(email)

        wait.until(
            EC.visibility_of_element_located(AuthPageLocators.PASSWORD_INPUT)
        ).send_keys("Password123")

        wait.until(
            EC.visibility_of_element_located(AuthPageLocators.REPEAT_PASSWORD_INPUT)
        ).send_keys("Password123")

        # submit
        submit = wait.until(
            EC.element_to_be_clickable(AuthPageLocators.REGISTER_SUBMIT_BUTTON)
        )
        driver.execute_script("arguments[0].click();", submit)

        # проверка — появился профиль
        profile = wait.until(
            EC.visibility_of_element_located(MainPageLocators.PROFILE_BUTTON)
        )

        assert profile.is_displayed()

    def test_invalid_email_registration(self, driver):
        wait = WebDriverWait(driver, 20)

        driver.get("https://qa-desk.stand.praktikum-services.ru/")

        close_modal_if_present(driver)

        login_btn = wait.until(
            EC.presence_of_element_located(MainPageLocators.LOGIN_BUTTON)
        )
        driver.execute_script("arguments[0].click();", login_btn)

        reg_btn = wait.until(
            EC.presence_of_element_located(AuthPageLocators.NO_ACCOUNT_BUTTON)
        )
        driver.execute_script("arguments[0].click();", reg_btn)

        wait.until(
            EC.visibility_of_element_located(AuthPageLocators.EMAIL_INPUT)
        ).send_keys("invalid_email")

        submit = wait.until(
            EC.element_to_be_clickable(AuthPageLocators.REGISTER_SUBMIT_BUTTON)
        )
        driver.execute_script("arguments[0].click();", submit)

        error = wait.until(
            EC.visibility_of_element_located(AuthPageLocators.ERROR_TEXT)
        )

        assert error.is_displayed()

    def test_existing_user_registration(self, driver):
        wait = WebDriverWait(driver, 20)

        driver.get("https://qa-desk.stand.praktikum-services.ru/")

        close_modal_if_present(driver)

        login_btn = wait.until(
            EC.presence_of_element_located(MainPageLocators.LOGIN_BUTTON)
        )
        driver.execute_script("arguments[0].click();", login_btn)

        reg_btn = wait.until(
            EC.presence_of_element_located(AuthPageLocators.NO_ACCOUNT_BUTTON)
        )
        driver.execute_script("arguments[0].click();", reg_btn)

        wait.until(
            EC.visibility_of_element_located(AuthPageLocators.EMAIL_INPUT)
        ).send_keys("pochta111@pochta.ru")

        wait.until(
            EC.visibility_of_element_located(AuthPageLocators.PASSWORD_INPUT)
        ).send_keys("Password123")

        wait.until(
            EC.visibility_of_element_located(AuthPageLocators.REPEAT_PASSWORD_INPUT)
        ).send_keys("Password123")

        submit = wait.until(
            EC.element_to_be_clickable(AuthPageLocators.REGISTER_SUBMIT_BUTTON)
        )
        driver.execute_script("arguments[0].click();", submit)

        error = wait.until(
            EC.visibility_of_element_located(AuthPageLocators.ERROR_TEXT)
        )

        assert error.is_displayed()