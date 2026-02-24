from playwright.sync_api import expect

from Pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.login_heading= page.get_by_role("heading", name="Login")
        self.username = page.get_by_role("textbox", name="Email Address")
        self.password = page.get_by_role("textbox", name="Password")
        self.login_button = page.locator("#login-btn")


    def verify_Login_Heading(self):
        expect(self.login_heading).to_be_visible()

    def enter_username(self,username):
        self.enter_text(self.username,username)

    def enter_password(self,password):
        self.enter_text(self.password,password)

    def click_on_Login(self):
        self.click_on_element(self.login_button)
