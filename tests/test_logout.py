from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from locators.locators import MainPageLocators, AuthPageLocators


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


def test_logout(driver):
    wait = WebDriverWait(driver, 20)

    driver.get("https://qa-desk.stand.praktikum-services.ru/")

    login(driver)

    close_modal_if_present(driver)

    logout_btn = wait.until(
        EC.visibility_of_element_located(MainPageLocators.LOGOUT_BUTTON)
    )

    driver.execute_script("arguments[0].click();", logout_btn)

    assert wait.until(
        EC.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON)
    )