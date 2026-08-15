from selenium.webdriver.common.by import By


class MainPageLocators:
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[@href='/account']")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    LOGO = (By.XPATH, "//div[contains(@class, 'AppHeader')]//a[@href='/']")
    BUNS_TAB = (By.XPATH, "//div[contains(@class, 'tab') and contains(., 'Булки')]")
    SAUCES_TAB = (By.XPATH, "//div[contains(@class, 'tab') and contains(., 'Соусы')]")
    FILLINGS_TAB = (By.XPATH, "//div[contains(@class, 'tab') and contains(., 'Начинки')]")
    FIRST_BUN = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]")
    # Счётчик на карточке: любой тег, класс содержит counter/Counter
    FIRST_BUN_COUNTER = (By.XPATH,
                         "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]"
                         "//*[contains(@class, 'counter') or contains(@class, 'Counter')]")
    # Зона перетаскивания булки в конструктор (верхняя)
    DROP_ZONE_TOP = (By.XPATH, "(//*[contains(text(), 'Перетяните булочку сюда')])[1]")
    CHECKOUT_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    CONSTRUCTOR_TAB_ACTIVE = (By.XPATH, "//a[@aria-current='page' and contains(., 'Конструктор')]")


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")


class RegisterPageLocators:
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
    PASSWORD_ERROR = (By.XPATH, "//p[contains(text(), 'Некорректный пароль')]")
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")
    SAVE_BUTTON = (By.XPATH, "//button[text()='Сохранить']")


class ForgotPasswordPageLocators:
    LOGIN_BUTTON = (By.XPATH, "//a[text()='Войти']")


class AccountPageLocators:
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(@class, 'Account_button')]")
    PROFILE_TITLE = (By.XPATH, "//h2[text()='Профиль']")
    SAVE_BUTTON = (By.XPATH, "//button[text()='Сохранить']")


class OrderFeedPageLocators:
    # На сайте надписи реально: "Выполнено за все время:" и "Выполнено за сегодня:"
    # (без «ё» и с двоеточием) — поэтому contains, а не точное совпадение
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//*[contains(text(), 'Выполнено за все время')]/following-sibling::*[1]")
    TODAY_ORDERS_COUNTER = (By.XPATH, "//*[contains(text(), 'Выполнено за сегодня')]/following-sibling::*[1]")
    ORDERS_IN_PROGRESS = (By.XPATH, "//*[contains(text(), 'В работе')]/following::ul[1]//li")
    FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")


class IngredientPopupLocators:
    POPUP = (By.XPATH, "//div[contains(@class, 'modal')]")
    CLOSE_BUTTON = (By.XPATH, "//div[contains(@class, 'modal')]//button[contains(@class, 'close')]")
    INGREDIENT_NAME = (By.XPATH, "//div[contains(@class, 'modal')]//h2")
    OVERLAY = (By.XPATH, "//div[contains(@class, 'overlay')]")
    ADD_BUTTON = (By.XPATH, "//div[contains(@class, 'modal')]//button[contains(text(), 'Добавить')]")

class OrderModalLocators:
    ORDER_MODAL = (By.XPATH, "//div[contains(@class, 'modal')]")
    ORDER_NUMBER = (By.XPATH, "//div[contains(@class, 'modal')]")
    CLOSE_BUTTON = (By.XPATH, "//div[contains(@class, 'modal')]//button[contains(@class, 'close')]")
    OVERLAY = (By.XPATH, "//div[contains(@class, 'overlay')]")
