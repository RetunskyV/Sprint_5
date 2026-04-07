from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import MainPageLocators
from data.urls import Urls


class TestLogout:
    def test_logout(self, driver, close_modal, login):
        wait = WebDriverWait(driver, 20)
        driver.get(Urls.BASE_URL)
        login()
        close_modal()
        logout_btn = wait.until(EC.visibility_of_element_located(MainPageLocators.LOGOUT_BUTTON))
        driver.execute_script("arguments[0].click();", logout_btn)
        assert wait.until(EC.visibility_of_element_located(MainPageLocators.LOGIN_BUTTON))