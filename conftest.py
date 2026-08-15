import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.ingredient import IngredientPopup
from pages.order_page import OrderFeedPage
from helpers.api_helpers import create_user, UI_BASE_URL
from locators import MainPageLocators


@pytest.fixture(params=["chrome", "firefox"], scope="function")
def driver(request):
    browser = request.param
    if browser == "chrome":
        options = ChromeOptions()
        # Раскомментировать для headless-режима:
        # options.add_argument("--headless")
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
    elif browser == "firefox":
        options = FirefoxOptions()
        # Если Firefox установлен не в стандартный путь — укажи реальный путь:
        # options.binary_location = r"C:\Program Files\Mozilla Firefox\firefox.exe"
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
    else:
        raise ValueError("Unsupported browser")
    driver.maximize_window()
    driver.get(UI_BASE_URL)
    yield driver
    driver.quit()


@pytest.fixture
def main_page(driver):
    return MainPage(driver)


@pytest.fixture
def login_page(driver):
    return LoginPage(driver)


@pytest.fixture
def ingredient_popup(driver):
    return IngredientPopup(driver)


@pytest.fixture
def order_feed_page(driver):
    return OrderFeedPage(driver)


@pytest.fixture
def auth_user():
    """Создаёт пользователя через API и возвращает его данные."""
    return create_user()


@pytest.fixture
def logged_in_driver(driver, auth_user):
    """Выполняет вход через UI и возвращает драйвер с авторизованной сессией."""
    main_page = MainPage(driver)
    main_page.click_login_button()
    login_page = LoginPage(driver)
    login_page.login(auth_user["email"], auth_user["password"])
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(MainPageLocators.CHECKOUT_BUTTON))
    return driver
