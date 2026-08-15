import allure
from pages.order_page import OrderFeedPage


@allure.epic("UI")
@allure.feature("Конструктор")
class TestConstructor:
    @allure.title("Переход по клику на «Конструктор»")
    def test_constructor_navigation(self, main_page):
        main_page.click_order_feed()
        feed_page = OrderFeedPage(main_page.driver)
        assert feed_page.is_feed_page_loaded(), "Не перешли на ленту заказов"
        main_page.click_constructor()
        assert main_page.is_constructor_active(), "Вкладка Конструктор не активна"

    @allure.title("Переход по клику на «Лента заказов»")
    def test_order_feed_navigation(self, main_page):
        main_page.click_order_feed()
        feed_page = OrderFeedPage(main_page.driver)
        assert feed_page.is_feed_page_loaded(), "Не перешли на ленту заказов"

    @allure.title("Клик на ингредиент открывает попап")
    def test_ingredient_popup_appears(self, main_page, ingredient_popup):
        main_page.click_first_bun()
        assert ingredient_popup.is_popup_visible(), "Попап не появился"
        assert ingredient_popup.get_ingredient_name() is not None, "Нет названия в попапе"

    @allure.title("Попап закрывается крестиком")
    def test_ingredient_popup_closes(self, main_page, ingredient_popup):
        main_page.click_first_bun()
        assert ingredient_popup.is_popup_visible(), "Попап не открылся"
        ingredient_popup.close_popup()
        assert not ingredient_popup.is_popup_visible(), "Попап не закрылся"

    @allure.title("При добавлении ингредиента счётчик увеличивается")
    def test_ingredient_counter_increases(self, main_page):
        initial = main_page.get_first_bun_counter()
        main_page.drag_first_bun_to_constructor()
        final = main_page.get_first_bun_counter()
        assert final > initial, f"Счётчик не увеличился (был {initial}, стал {final})"
