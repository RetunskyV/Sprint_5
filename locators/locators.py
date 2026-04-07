from selenium.webdriver.common.by import By


class MainPageLocators:
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(),'Вход')]")
    CREATE_AD_BUTTON = (By.XPATH, "//button[contains(text(),'Разместить')]")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(),'Выйти')]")
    PROFILE_BUTTON = (By.CSS_SELECTOR, "button.circleSmall")
    CLOSE_MODAL_BUTTON = (By.CSS_SELECTOR, "button.popUp_XBtn__uEWoB")


class AuthPageLocators:
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(),'Нет аккаунта')]")
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    REPEAT_PASSWORD_INPUT = (By.NAME, "submitPassword")
    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit']")
    LOGIN_SUBMIT_BUTTON = (By.XPATH, "//button[contains(text(),'Войти')]")
    REGISTER_SUBMIT_BUTTON = (By.XPATH, "//button[contains(text(),'Создать')]")
    ERROR_TEXT = (By.XPATH, "//span[text()='Ошибка']")
    LOGIN_MODAL = (By.XPATH, "//div[contains(@class,'popUp')]")


class AdPageLocators:
    NAME_INPUT = (By.NAME, "name")
    DESCRIPTION_INPUT = (By.NAME, "description")
    PRICE_INPUT = (By.NAME, "price")
    CATEGORY_SELECT = (By.NAME, "category")
    CITY_SELECT = (By.NAME, "city")
    CONDITION_NEW = (By.XPATH, "//label[contains(text(),'Новый')]")
    PUBLISH_BUTTON = (By.XPATH, "//button[contains(text(),'Опубликовать')]")
    ADS_CARDS = (By.XPATH, "//div[contains(@class,'card')]")
    DROPDOWN_OPTIONS = (By.XPATH, "//button[contains(@class,'dropDownMenu_btn')]")
    UNAUTHORIZED_MODAL = (By.XPATH, "//*[contains(text(),'Чтобы разместить')]")