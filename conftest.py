import pytest
from playwright.sync_api import sync_playwright

@pytest.fixture(params=["chrome", "firefox","msedge","webkit"])
# @pytest.fixture(params=["firefox"])
def page(request):
    browser_name = request.param
    with sync_playwright() as p:
        if browser_name == "chrome":
            browser = p.chromium.launch(channel="chrome", headless=False)
        elif browser_name == "firefox":
            browser = p.firefox.launch(headless=False)
        elif browser_name == "msedge":
            browser = p.chromium.launch(channel="msedge",headless=False)
        elif browser_name == "webkit":
            browser = p.webkit.launch(headless=False)
        context = browser.new_context()
        # context = browser.new_context(viewport={"width": 1920, "height": 1080})
        context.set_default_timeout(100000)
        context.set_default_navigation_timeout(100000)
        page = context.new_page()

        # page.goto("https://www.guvi.in")

        yield page
        context.close()
        browser.close()


