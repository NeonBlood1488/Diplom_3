from selenium.webdriver.common.by import By

class MainPageLocators:
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[text()='Войти в аккаунт']")
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//a[@href='/account']")
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента заказов']")
    LOGO = (By.XPATH, "//a[@href='/']")
    BUNS_TAB = (By.XPATH, "//span[text()='Булки']/parent::div")
    SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']/parent::div")
    FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']/parent::div")
    FIRST_BUN = (By.XPATH, "//h2[text()='Булки']/following-sibling::div//div[contains(@class, 'ingredient')][1]")
    FIRST_BUN_COUNTER = (By.XPATH, "//h2[text()='Булки']/following-sibling::div//div[contains(@class, 'ingredient')][1]//div[contains(@class, 'counter')]")
    CHECKOUT_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    CONSTRUCTOR_TAB_ACTIVE = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current') and contains(., 'Конструктор')]")

class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")

class OrderFeedPageLocators:
    TOTAL_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за всё время']/following-sibling::p")
    TODAY_ORDERS_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня']/following-sibling::p")
    ORDERS_IN_PROGRESS = (By.XPATH, "//ul[contains(@class, 'orders')]//li[contains(@class, 'order')]")
    FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")

class IngredientPopupLocators:
    POPUP = (By.XPATH, "//div[contains(@class, 'modal')]")
    CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'modal__close')]")
    INGREDIENT_NAME = (By.XPATH, "//div[contains(@class, 'modal')]//h2")

class OrderModalLocators:
    ORDER_NUMBER = (By.XPATH, "//div[contains(@class, 'modal')]//h2")
    CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'modal__close')]")
