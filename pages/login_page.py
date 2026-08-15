from pages.base_page import BasePage
from locators import LoginPageLocators

class LoginPage(BasePage):
    def set_email(self, email):
        self.find_element(LoginPageLocators.EMAIL_INPUT).send_keys(email)

    def set_password(self, password):
        self.find_element(LoginPageLocators.PASSWORD_INPUT).send_keys(password)

    def click_login_button(self):
        self.click(LoginPageLocators.LOGIN_BUTTON)

    def login(self, email, password):
        self.set_email(email)
        self.set_password(password)
        self.click_login_button()
