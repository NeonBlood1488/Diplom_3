from selenium.webdriver.common.by import By

class MainPageLocators:
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    FIRST_BUN = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]")
    DROP_ZONE_TOP = (By.XPATH, "(//*[contains(text(), 'Перетяните булочку сюда')])[1]")
    CHECKOUT_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    CONSTRUCTOR_TAB_ACTIVE = (By.XPATH, "//a[@aria-current='page' and contains(., 'Конструктор')]")


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")


class OrderFeedPageLocators:
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//*[contains(text(), 'Выполнено за все время')]/following-sibling::*[1]")
    TODAY_ORDERS_COUNTER = (By.XPATH, "//*[contains(text(), 'Выполнено за сегодня')]/following-sibling::*[1]")
    ORDERS_IN_PROGRESS = (By.XPATH, "//*[contains(text(), 'В работе')]/following::ul[1]//li")
    FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")


class IngredientPopupLocators:
    POPUP = (By.XPATH, "//div[contains(@class, 'modal')]")
    CLOSE_BUTTON = (By.XPATH, "//div[contains(@class, 'modal')]//button[contains(@class, 'close')]")
    INGREDIENT_NAME = (By.XPATH, "//div[contains(@class, 'modal')]//h2")
    OVERLAY = (By.XPATH, "//div[contains(@class, 'overlay')]")


class OrderModalLocators:
    ORDER_MODAL = (By.XPATH, "//div[contains(@class, 'modal')]")
    CLOSE_BUTTON = (By.XPATH, "//div[contains(@class, 'modal')]//button[contains(@class, 'close')]")
    OVERLAY = (By.XPATH, "//div[contains(@class, 'overlay')]")
