import allure
from pages.base_page import BasePage
from locators import MainPageLocators, OrderModalLocators

class MainPage(BasePage):
    @allure.step("Клик по кнопке «Конструктор»")
    def click_constructor(self):
        self.click(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Клик по кнопке «Лента заказов»")
    def click_order_feed(self):
        self.click(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Клик по первой булке")
    def click_first_bun(self):
        self.click(MainPageLocators.FIRST_BUN)

    @allure.step("Получить счётчик первой булки")
    def get_first_bun_counter(self):
        try:
            return int(self.get_text(MainPageLocators.FIRST_BUN_COUNTER))
        except:
            return 0

    @allure.step("Клик по кнопке «Оформить заказ»")
    def click_checkout(self):
        self.click(MainPageLocators.CHECKOUT_BUTTON)

    @allure.step("Проверить, что вкладка «Конструктор» активна")
    def is_constructor_active(self):
        return self.is_element_visible(MainPageLocators.CONSTRUCTOR_TAB_ACTIVE)

    @allure.step("Получить номер заказа из модального окна")
    def get_order_number_from_modal(self):
        return self.get_text(OrderModalLocators.ORDER_NUMBER)

    @allure.step("Закрыть модальное окно с номером заказа")
    def close_order_modal(self):
        self.click(OrderModalLocators.CLOSE_BUTTON)
