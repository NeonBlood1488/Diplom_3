import allure
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage
from locators import OrderFeedPageLocators


class OrderFeedPage(BasePage):
    @staticmethod
    def _normalize_number(text):
        """Отбрасывает не-цифры и ведущие нули: '0395370' -> '395370'."""
        digits = "".join(ch for ch in text if ch.isdigit())
        return str(int(digits)) if digits else ""

    @allure.step("Получить количество заказов за всё время")
    def get_total_orders_count(self):
        return int(self.get_text(OrderFeedPageLocators.TOTAL_ORDERS_COUNTER))

    @allure.step("Получить количество заказов за сегодня")
    def get_today_orders_count(self):
        return int(self.get_text(OrderFeedPageLocators.TODAY_ORDERS_COUNTER))

    @allure.step("Получить список номеров заказов в работе")
    def get_orders_in_progress(self):
        elements = self.driver.find_elements(*OrderFeedPageLocators.ORDERS_IN_PROGRESS)
        return [self._normalize_number(el.text) for el in elements]

    @allure.step("Проверить, что номер заказа есть в «В работе»")
    def is_order_in_progress(self, expected_number):
        return self._normalize_number(expected_number) in self.get_orders_in_progress()

    @allure.step("Ожидать появления номера заказа в «В работе»")
    def wait_for_order_number_in_progress(self, expected_number, timeout=30):
        WebDriverWait(self.driver, timeout).until(
            lambda d: self.is_order_in_progress(expected_number),
            message=f"Заказ {expected_number} не появился в «В работе»"
        )

    @allure.step("Ожидать роста счётчика «Выполнено за всё время»")
    def wait_for_total_orders_increase(self, initial, timeout=30):
        WebDriverWait(self.driver, timeout).until(
            lambda d: self.get_total_orders_count() > initial,
            message="Счётчик за всё время не вырос"
        )

    @allure.step("Ожидать роста счётчика «Выполнено за сегодня»")
    def wait_for_today_orders_increase(self, initial, timeout=30):
        WebDriverWait(self.driver, timeout).until(
            lambda d: self.get_today_orders_count() > initial,
            message="Счётчик за сегодня не вырос"
        )

    @allure.step("Проверить, что страница ленты загружена")
    def is_feed_page_loaded(self):
        return self.is_element_visible(OrderFeedPageLocators.FEED_TITLE)
