class BasePage():
    def __init__(self, page):
        self.page = page

    def wait_for_element(self,locator):
        locator.wait_for(state="visible")

    def navigate_to_url(self, url):
        self.page.goto(url, wait_until="domcontentloaded")

    def click_on_element(self,locator):
        self.wait_for_element(locator)
        locator.click()

    def enter_text(self,locator,text):
        self.wait_for_element(locator)
        locator.fill(text)

    def get_page_title(self):
        return self.page.title()

    def get_current_url(self):
        return self.page.url
