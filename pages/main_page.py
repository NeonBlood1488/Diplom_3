import re
import time
import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException
from pages.base_page import BasePage
from locators import MainPageLocators, OrderModalLocators

LOWER = "translate(@class, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz')"

# JS-эмуляция HTML5 drag&drop — фолбэк, когда ActionChains не срабатывает
DRAG_DROP_JS = """
const source = arguments[0], target = arguments[1];
const dataTransfer = new DataTransfer();
function fire(el, type) {
    const rect = el.getBoundingClientRect();
    el.dispatchEvent(new DragEvent(type, {
        bubbles: true, cancelable: true, dataTransfer: dataTransfer,
        clientX: rect.left + rect.width / 2, clientY: rect.top + rect.height / 2
    }));
}
fire(source, 'dragstart');
fire(target, 'dragenter');
fire(target, 'dragover');
fire(target, 'drop');
fire(source, 'dragend');
"""


class MainPage(BasePage):
    @allure.step("Клик по кнопке «Войти в аккаунт»")
    def click_login_button(self):
        self.click(MainPageLocators.LOGIN_BUTTON_MAIN)

    @allure.step("Клик по кнопке «Конструктор»")
    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Клик по кнопке «Лента заказов» (через JS, чтобы избежать перехвата)")
    def click_order_feed(self):
        element = self.find_element(MainPageLocators.ORDER_FEED_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Клик по первой булке (открывает попап, не добавляет)")
    def click_first_bun(self, attempts=3):
        self.wait_for_visibility(MainPageLocators.FIRST_BUN)
        for _ in range(attempts):
            try:
                self.click(MainPageLocators.FIRST_BUN)
                return
            except ElementClickInterceptedException:
                time.sleep(1)
        self.driver.execute_script(
            "arguments[0].click();",
            self.find_element(MainPageLocators.FIRST_BUN))

    @allure.step("Перетащить первую булку в конструктор (добавляет в заказ)")
    def drag_first_bun_to_constructor(self, attempts=2):
        for _ in range(attempts):
            initial = self.get_first_bun_counter()
            source = self.wait_for_visibility(MainPageLocators.FIRST_BUN)
            target = self.wait_for_visibility(MainPageLocators.DROP_ZONE_TOP)
            self.driver.execute_script(
                "arguments[0].scrollIntoView({block:'center'});", source)
            try:
                ActionChains(self.driver).drag_and_drop(source, target).perform()    # Попытка 1: обычный ActionChains
            except Exception:
                pass
            if self._wait_counter_increase(initial):
                return
            try:
                self.driver.execute_script(DRAG_DROP_JS, source, target)             # Попытка 2: JS-эмуляция HTML5 DnD
            except Exception:
                pass
            if self._wait_counter_increase(initial):
                return
        raise AssertionError("Не удалось добавить булку в конструктор")

    def _wait_counter_increase(self, initial, timeout=4):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: self.get_first_bun_counter() > initial)
            return True
        except TimeoutException:
            return False

    @allure.step("Получить счётчик первой булки")
    def get_first_bun_counter(self):
        counter_locator = (
            MainPageLocators.FIRST_BUN[0],
            "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]"
            f"//*[contains({LOWER}, 'count')]")
        try:
            return int(self.find_element(counter_locator, timeout=2).text)  # короткий таймаут, чтобы не висеть по 10 лет в каждом поле
        except Exception:
            pass
        try:
            lines = [l.strip() for l in self.get_text(MainPageLocators.FIRST_BUN).split("\n") if l.strip()]
            if len(lines) >= 3 and lines[0].isdigit():
                return int(lines[0])
        except Exception:
            pass
        return 0

    @allure.step("Ждать, пока счётчик первой булки станет {expected}")
    def wait_for_first_bun_counter(self, expected, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: self.get_first_bun_counter() == expected,
            message=f"Счётчик не стал равен {expected}")

    @allure.step("Ожидать, пока кнопка «Оформить заказ» станет кликабельной")
    def wait_checkout_clickable(self, timeout=10):
        WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(MainPageLocators.CHECKOUT_BUTTON))

    @allure.step("Клик по кнопке «Оформить заказ» (через JS для надёжности)")
    def click_checkout(self):
        self.wait_checkout_clickable()
        element = self.find_element(MainPageLocators.CHECKOUT_BUTTON)
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Проверить, что вкладка «Конструктор» активна")
    def is_constructor_active(self):
        return self.is_element_visible(MainPageLocators.CONSTRUCTOR_TAB_ACTIVE)

    @allure.step("Получить номер заказа из модального окна")
    def get_order_number_from_modal(self):
        modal = WebDriverWait(self.driver, 15).until(EC.visibility_of_element_located(OrderModalLocators.ORDER_MODAL))

        def _real_number(d):
            match = re.search(r"(\d+)", modal.text)
            number = match.group(1) if match else None
            return number if (number and number != "9999") else None   # 9999 — заглушка "id заказа", пока сервер не вернул номер

        return WebDriverWait(self.driver, 15).until(
            _real_number,
            message="Модалка не показала реальный номер заказа (осталась заглушка 9999)")

    @allure.step("Закрыть модальное окно с номером заказа")
    def close_order_modal(self):
        button = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(OrderModalLocators.CLOSE_BUTTON))
        self.driver.execute_script("arguments[0].click();", button)
        WebDriverWait(self.driver, 5).until(EC.invisibility_of_element_located(OrderModalLocators.ORDER_MODAL))
        try:
            WebDriverWait(self.driver, 5).until(EC.invisibility_of_element_located(OrderModalLocators.OVERLAY))
        except Exception:
            pass
