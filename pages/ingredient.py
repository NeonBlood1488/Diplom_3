import allure
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage
from locators import IngredientPopupLocators

class IngredientPopup(BasePage):
    @allure.step("Проверить, что попап виден")
    def is_popup_visible(self):
        return self.is_element_visible(IngredientPopupLocators.POPUP)

    @allure.step("Закрыть попап крестиком")
    def close_popup(self):
        try:
            self.click(IngredientPopupLocators.CLOSE_BUTTON)
        except Exception:
            try:
                self.click(IngredientPopupLocators.OVERLAY)
            except Exception:
                from selenium.webdriver.common.keys import Keys
                self.driver.find_element("tag name", "body").send_keys(Keys.ESCAPE)
        WebDriverWait(self.driver, 5).until(
            lambda d: not self.is_popup_visible())

    @allure.step("Получить название ингредиента в попапе")
    def get_ingredient_name(self):
        return self.get_text(IngredientPopupLocators.INGREDIENT_NAME)
