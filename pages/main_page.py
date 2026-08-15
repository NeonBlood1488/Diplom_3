import re

import allure
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from locators import MainPageLocators, OrderModalLocators

# JS-эмуляция HTML5 drag&drop (react-dnd не реагирует на ActionChains)
DND_JS = """
(function(source, target) {
    const dt = new DataTransfer();
    const fire = (el, type) => {
        const ev = new DragEvent(type, {
            bubbles: true, cancelable: true, dataTransfer: dt, view: window
        });
        el.dispatchEvent(ev);
    };
    fire(source, 'dragstart');
    fire(target, 'dragenter');
    fire(target, 'dragover');
    fire(target, 'drop');
    fire(source, 'dragend');
})(arguments[0], arguments[1]);
"""

# Для поиска класса без учёта регистра
LOWER = "translate(@class, 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz')"


class MainPage(BasePage):
    @allure.step("Клик по кнопке «Войти в аккаунт»")
    def click_login_button(self):
        self.click(MainPageLocators.LOGIN_BUTTON_MAIN)

    @allure.step("Клик по кнопке «Конструктор»")
    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Клик по кнопке «Лента заказов»")
    def click_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Клик по первой булке (открывает попап)")
    def click_first_bun(self):
        self.click(MainPageLocators.FIRST_BUN)

    @allure.step("Перетащить первую булку в конструктор")
    def drag_first_bun_to_constructor(self):
        source = self.find_element(MainPageLocators.FIRST_BUN)
        target = self.find_element(MainPageLocators.DROP_ZONE_TOP)
        self.driver.execute_script(DND_JS, source, target)

    @allure.step("Получить счётчик первой булки")
    def get_first_bun_counter(self):
        # 1) Ищем счётчик по любому классу, содержащему "count" в любом регистре
        counter_locator = (
            MainPageLocators.FIRST_BUN[0],
            "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]"
            f"//*[contains({LOWER}, 'count')]"
        )
        try:
            return int(self.get_text(counter_locator))
        except Exception:
            pass
        # 2) Фолбэк: первая строка текста карточки, если строк >= 3 и первая — число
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
            lambda d: self.get_first_bun_counter() == expected)

    @allure.step("Клик по кнопке «Оформить заказ»")
    def click_checkout(self):
        self.click(MainPageLocators.CHECKOUT_BUTTON)

    @allure.step("Проверить, что вкладка «Конструктор» активна")
    def is_constructor_active(self):
        return self.is_element_visible(MainPageLocators.CONSTRUCTOR_TAB_ACTIVE)

    @allure.step("Получить номер заказа из модального окна")
    def get_order_number_from_modal(self):
        # Читаем только ВИДИМУЮ модалку, номер вытаскиваем регуляркой
        for modal in self.driver.find_elements(*OrderModalLocators.ORDER_MODAL):
            if modal.is_displayed():
                match = re.search(r"(\d+)", modal.text)
                if match:
                    return match.group(1)
        raise AssertionError("Не нашли видимую модалку с номером заказа")

    @allure.step("Закрыть модальное окно с номером заказа")
    def close_order_modal(self):
        # JS-клик не боится перехвата оверлеем и "not interactable"
        button = self.find_element(OrderModalLocators.CLOSE_BUTTON)
        self.driver.execute_script("arguments[0].click();", button)
        WebDriverWait(self.driver, 5).until(
            lambda d: not self.is_element_visible(OrderModalLocators.ORDER_MODAL))
