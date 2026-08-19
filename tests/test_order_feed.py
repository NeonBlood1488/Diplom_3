import allure

@allure.epic("UI")
@allure.feature("Лента заказов")
class TestOrderFeed:
    @allure.title("При создании заказа счётчик «Выполнено за всё время» увеличивается")
    def test_total_orders_counter_increases(self, logged_in_driver, main_page, order_feed_page):
        main_page.click_order_feed()
        initial_total = order_feed_page.get_total_orders_count()
        main_page.click_constructor()
        main_page.drag_first_bun_to_constructor()
        main_page.wait_checkout_clickable()
        main_page.click_checkout()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_order_modal()
        main_page.click_order_feed()
        order_feed_page.wait_for_total_orders_increase(initial_total)
        assert order_feed_page.get_total_orders_count() > initial_total
        order_feed_page.wait_for_order_number_in_progress(order_number)
        assert order_feed_page.is_order_in_progress(order_number)

    @allure.title("При создании заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_today_orders_counter_increases(self, logged_in_driver, main_page, order_feed_page):
        main_page.click_order_feed()
        initial_today = order_feed_page.get_today_orders_count()
        main_page.click_constructor()
        main_page.drag_first_bun_to_constructor()
        main_page.wait_checkout_clickable()
        main_page.click_checkout()
        main_page.get_order_number_from_modal()
        main_page.close_order_modal()
        main_page.click_order_feed()
        order_feed_page.wait_for_today_orders_increase(initial_today)
        assert order_feed_page.get_today_orders_count() > initial_today

    @allure.title("Номер заказа появляется в «В работе»")
    def test_order_number_appears_in_progress(self, logged_in_driver, main_page, order_feed_page):
        main_page.click_constructor()
        main_page.drag_first_bun_to_constructor()
        main_page.wait_checkout_clickable()
        main_page.click_checkout()
        order_number = main_page.get_order_number_from_modal()
        main_page.close_order_modal()
        main_page.click_order_feed()
        order_feed_page.wait_for_order_number_in_progress(order_number)
        assert order_feed_page.is_order_in_progress(order_number)
