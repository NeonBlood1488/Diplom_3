import allure
from pages.base_page import BasePage
from locators import OrderFeedPageLocators

class OrderFeedPage(BasePage):
    @allure.step("Получить количество заказов за всё время")
    def get_total_orders_count(self):
        return int(self.get_text(OrderFeedPageLocators.TOTAL_ORDERS_COUNTER))

    @allure.step("Получить количество заказов за сегодня")
    def get_today_orders_count(self):
        return int(self.get_text(OrderFeedPageLocators.TODAY_ORDERS_COUNTER))

    @allure.step("Получить список номеров заказов в работе")
    def get_orders_in_progress(self):
        elements = self.driver.find_elements(*OrderFeedPageLocators.ORDERS_IN_PROGRESS)
        return [el.text for el in elements]

    @allure.step("Ожидать появления номера заказа в списке «В работе»")
    def wait_for_order_number_in_progress(self, expected_number, timeout=15):
        self.wait.until(lambda d: expected_number in self.get_orders_in_progress())

    @allure.step("Проверить, что страница ленты загружена")
    def is_feed_page_loaded(self):
        return self.is_element_visible(OrderFeedPageLocators.FEED_TITLE)
