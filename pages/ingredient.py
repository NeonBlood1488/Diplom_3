import allure
from pages.base_page import BasePage
from locators import IngredientPopupLocators

class IngredientPopup(BasePage):
    @allure.step("Проверить, что попап виден")
    def is_popup_visible(self):
        return self.is_element_visible(IngredientPopupLocators.POPUP)

    @allure.step("Закрыть попап крестиком")
    def close_popup(self):
        self.click(IngredientPopupLocators.CLOSE_BUTTON)

    @allure.step("Получить название ингредиента в попапе")
    def get_ingredient_name(self):
        return self.get_text(IngredientPopupLocators.INGREDIENT_NAME)
