import allure

@allure.epic("UI")
@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("При создании заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_orders_counter_increases(self, logged_in_driver, main_page, order_feed_page):
        # Запоминаем начальное значение
        main_page.click_order_feed()
        initial_total = order_feed_page.get_total_orders_count()

        # Создаём заказ
        main_page.click_constructor()
        main_page.click_first_bun()
        main_page.click_checkout()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_order_modal()

        # Проверяем счётчик
        main_page.click_order_feed()
        new_total = order_feed_page.get_total_orders_count()
        assert new_total > initial_total, "Счётчик за всё время не увеличился"

        # Проверяем, что заказ появился в работе
        order_feed_page.wait_for_order_number_in_progress(order_number)
        assert order_number in order_feed_page.get_orders_in_progress(), "Номер не появился в «В работе»"

    @allure.title("При создании заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_today_orders_counter_increases(self, logged_in_driver, main_page, order_feed_page):
        main_page.click_order_feed()
        initial_today = order_feed_page.get_today_orders_count()

        main_page.click_constructor()
        main_page.click_first_bun()
        main_page.click_checkout()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_order_modal()

        main_page.click_order_feed()
        new_today = order_feed_page.get_today_orders_count()
        assert new_today > initial_today, "Счётчик за сегодня не увеличился"

    @allure.title("Номер заказа появляется в «В работе»")
    def test_order_number_appears_in_progress(self, logged_in_driver, main_page, order_feed_page):
        main_page.click_constructor()
        main_page.click_first_bun()
        main_page.click_checkout()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_order_modal()

        main_page.click_order_feed()
        order_feed_page.wait_for_order_number_in_progress(order_number)
        assert order_number in order_feed_page.get_orders_in_progress(), "Номер не появился"
