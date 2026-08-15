import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from pages.main_page import MainPage
from pages.order_page import OrderFeedPage
from pages.ingredient import IngredientPopup
from helpers.api_helpers import create_user, UI_BASE_URL

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser = request.param
    if browser == "chrome":
        options = ChromeOptions()
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
    elif browser == "firefox":
        options = FirefoxOptions()
        options.binary_location = r"C:\Program Files\Mozilla Firefox\firefox.exe"  # Указать путь к firefox.exe!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
    else:
        raise ValueError("Unsupported browser")
    driver.get(UI_BASE_URL)
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def main_page(driver):
    return MainPage(driver)

@pytest.fixture
def order_feed_page(driver):
    return OrderFeedPage(driver)

@pytest.fixture
def ingredient_popup(driver):
    return IngredientPopup(driver)

@pytest.fixture
def auth_user():
    return create_user()

@pytest.fixture
def logged_in_driver(driver, auth_user):
    driver.get(UI_BASE_URL)
    token = auth_user["accessToken"]
    driver.add_cookie({"name": "accessToken", "value": token})
    driver.refresh()
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.common.by import By
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//button[text()='Оформить заказ']")))
    return driver
