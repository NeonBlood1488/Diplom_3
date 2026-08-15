from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator, timeout=None):
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(EC.presence_of_element_located(locator))

    def click(self, locator, timeout=None):
        self.find_element(locator, timeout).click()

    def get_text(self, locator):
        return self.find_element(locator).text

    def is_element_visible(self, locator, timeout=5):
        try:
            # Используем переданный timeout
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)).is_displayed()
        except TimeoutException:
            return False

    def wait_for_visibility(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator))
