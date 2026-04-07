import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import MainPageLocators, AuthPageLocators
from data.users import User
from data.urls import Urls


@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()


@pytest.fixture
def close_modal(driver):
    def _close():
        try:
            WebDriverWait(driver, 3).until(
                EC.element_to_be_clickable(MainPageLocators.CLOSE_MODAL_BUTTON)
            ).click()
        except:
            pass
    return _close


@pytest.fixture
def login(driver, close_modal):
    def _login():
        wait = WebDriverWait(driver, 20)
        close_modal()
        login_btn = wait.until(EC.presence_of_element_located(MainPageLocators.LOGIN_BUTTON))
        driver.execute_script("arguments[0].click();", login_btn)
        wait.until(EC.visibility_of_element_located(AuthPageLocators.LOGIN_MODAL))
        driver.find_element(*AuthPageLocators.EMAIL_INPUT).send_keys(User.EXISTING_EMAIL)
        driver.find_element(*AuthPageLocators.PASSWORD_INPUT).send_keys(User.EXISTING_PASSWORD)
        submit = wait.until(EC.visibility_of_element_located(AuthPageLocators.LOGIN_SUBMIT_BUTTON))
        driver.execute_script("arguments[0].click();", submit)
        wait.until(EC.visibility_of_element_located(MainPageLocators.PROFILE_BUTTON))
    return _login