from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import MainPageLocators, AuthPageLocators
from data.urls import Urls
from data.users import User


class TestLogin:
    def test_login(self, driver, close_modal):
        wait = WebDriverWait(driver, 20)
        driver.get(Urls.BASE_URL)
        close_modal()
        login_btn = wait.until(EC.presence_of_element_located(MainPageLocators.LOGIN_BUTTON))
        driver.execute_script("arguments[0].click();", login_btn)
        wait.until(EC.visibility_of_element_located(AuthPageLocators.LOGIN_MODAL))
        driver.find_element(*AuthPageLocators.EMAIL_INPUT).send_keys(User.EXISTING_EMAIL)
        driver.find_element(*AuthPageLocators.PASSWORD_INPUT).send_keys(User.EXISTING_PASSWORD)
        submit = wait.until(EC.visibility_of_element_located(AuthPageLocators.LOGIN_SUBMIT_BUTTON))
        driver.execute_script("arguments[0].click();", submit)
        assert wait.until(EC.visibility_of_element_located(MainPageLocators.PROFILE_BUTTON))