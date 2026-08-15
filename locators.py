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
    FIRST_BUN_COUNTER = (By.XPATH, "(//a[contains(@class, 'BurgerIngredient_ingredient')])[1]//div[contains(@class, 'counter')]")
    CHECKOUT_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    CONSTRUCTOR_TAB_ACTIVE = (By.XPATH, "//a[@aria-current='page' and contains(., 'Конструктор')]")

class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")          # Поле Email
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")      # Поле Пароль
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")                                 # Кнопка "Войти"
    REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")                        # Ссылка "Зарегистрироваться"
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")                # Ссылка "Восстановить пароль"

class RegisterPageLocators:
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")        # Поле "Имя"
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")     # Поле "Email"
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input") # Поле Пароль
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")            # Кнопка "Зарегистрироваться"
    PASSWORD_ERROR = (By.XPATH, "//p[contains(text(), 'Некорректный пароль')]")      # Ошибка для пароля
    LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")                                   # Ссылка на странице регистрации
    SAVE_BUTTON = (By.XPATH, "//button[text()='Сохранить']")                         # Кнопка "Сохранить" во всплывающем окне подтверждения

class ForgotPasswordPageLocators:
    LOGIN_BUTTON = (By.XPATH, "//a[text()='Войти']")          # Кнопка "Войти" на странице восстановления

class AccountPageLocators:
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(@class, 'Account_button')]")    # Кнопка "Выйти" в личном кабинете     
    PROFILE_TITLE = (By.XPATH, "//h2[text()='Профиль']")      # Заголовок "Профиль" (для проверки входа)
    SAVE_BUTTON = (By.XPATH, "//button[text()='Сохранить']")  # Кнопка "Сохранить" в модальном окне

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
