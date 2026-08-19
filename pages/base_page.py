from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def find_element(self, locator, timeout=None):
        wait = WebDriverWait(self.driver, timeout) if timeout else self.wait
        return wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def click(self, locator, timeout=None):
        self.find_element(locator, timeout).click()

    def get_text(self, locator):
        return self.find_element(locator).text

    def is_element_visible(self, locator, timeout=5):
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)).is_displayed()
        except TimeoutException:
            return False

    def wait_for_visibility(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator))

    # --- Новые методы для устранения прямых обращений к driver ---

    def execute_script(self, script, *args):
        return self.driver.execute_script(script, *args)

    def send_keys_to_element(self, locator, keys):
        self.find_element(locator).send_keys(keys)

    def wait_for_condition(self, condition, timeout=5):
        WebDriverWait(self.driver, timeout).until(condition)

    def drag_and_drop(self, source, target):
        ActionChains(self.driver).drag_and_drop(source, target).perform()
