from playwright.sync_api import expect

from Pages.base_page import BasePage
from Pages.loginPage import LoginPage


class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.login_button = page.get_by_role("button", name="Login")
        self.signup_button = page.get_by_role("button", name="Sign up")
        self.dobby_assistant = self.page.locator("#zsiq_float")

    def launch_url(self,url):
        self.navigate_to_url(url)

    def get_title(self):
        return self.get_page_title()

    def click_Login_button(self):
        self.click_on_element(self.login_button)

    def click_on_SignUp_Button(self):
        self.click_on_element(self.signup_button)

    def validate_menu_items_displayed(self, items):
        for item in items:
            locator = self.page.locator("div.group.relative.cursor-pointer").filter(has_text=item)
            expect(locator).to_be_visible()
            expect(locator).to_be_enabled()

    def validate_Dobby_Guvi_Assistant(self):
        expect(self.dobby_assistant).to_be_visible(timeout=15000)
        expect(self.dobby_assistant).to_be_enabled(timeout=15000)


