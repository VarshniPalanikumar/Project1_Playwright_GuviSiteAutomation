from playwright.sync_api import expect

from Pages.homePage import HomePage
from Pages.loginPage import LoginPage


def test_CASE1_launching_url(page):
    home = HomePage(page)
    home.launch_url("https://www.guvi.in")

def test_CASE2_Verify_Title(page):
    home = HomePage(page)
    home.launch_url("https://www.guvi.in")
    expect(page).to_have_title(
        "HCL GUVI | Learn to code in your native language"
    )

def test_CASE3_LoginButton_Visibility(page):
    home = HomePage(page)
    home.launch_url("https://www.guvi.in")
    expect(page.get_by_role("button", name="Login")).to_be_visible()
    home.click_Login_button()
    page.wait_for_url("https://www.guvi.in/sign-in/?sourceUri=http%3A%2F%2Fwww.guvi.in%2F")
    login_page = LoginPage(page)
    login_page.verify_Login_Heading()
    expect(page.get_by_role("heading",name="Login")).to_have_text("Login")

def test_CASE4_And_5_SignUPButton_Visibility(page):
    home = HomePage(page)
    home.launch_url("https://www.guvi.in")
    expect(page.get_by_role("button", name="Sign up")).to_be_visible()
    home.click_on_SignUp_Button()
    page.wait_for_url("https://www.guvi.in/register/?sourceUri=http%3A%2F%2Fwww.guvi.in%2F")
    expect(page.get_by_role("heading",name="Sign Up")).to_be_visible()

def test_CASE6_Valid_Login(page):
    home = HomePage(page)
    home.launch_url("https://www.guvi.in")
    expect(page.get_by_role("button", name="Login")).to_be_visible()
    home.click_Login_button()
    page.wait_for_url("**/sign-in**")
    login = LoginPage(page)
    login.enter_username("varshnipalanikumar@gmail.com")
    login.enter_password("Varsh@1995")
    login.click_on_Login()
    page.wait_for_url("https://www.guvi.in/")
    expect(page.get_by_role("img", name="Profile", exact=True)).to_be_visible()


def test_CASE7_Invalid_Login(page):
    home = HomePage(page)
    home.launch_url("https://www.guvi.in")
    expect(page.get_by_role("button", name="Login")).to_be_visible()
    home.click_Login_button()
    # page.wait_for_url("https://www.guvi.in/sign-in/?sourceUri=http%3A%2F%2Fwww.guvi.in%2F")
    # expect(page).to_have_url("**/sign-in**")
    login = LoginPage(page)
    # page.wait_for_load_state("domcontentloaded")
    login.enter_username("abc")
    login.enter_password("123")
    login.click_on_Login()
    expect(page.get_by_text("Incorrect Email or Password").first).to_be_visible()


def test_CASE8_HomePage_MenuItems(page):
    home=HomePage(page)
    home.launch_url("https://www.guvi.in")
    page.wait_for_load_state("networkidle")
    menu = ["LIVE Classes", "Courses", "Practice"]
    home.validate_menu_items_displayed(menu)

def test_CASE9_Validate_Dobby_Guvi_Assistant(page):
    home = HomePage(page)
    home.launch_url("https://www.guvi.in")
    page.wait_for_load_state("networkidle")
    home.validate_Dobby_Guvi_Assistant()

def test_CASE10_Validate_Logout(page):
    home = HomePage(page)
    home.launch_url("https://www.guvi.in")
    expect(page.get_by_role("button", name="Login")).to_be_visible()
    home.click_Login_button()
    page.wait_for_load_state("networkidle")
    page.wait_for_url("**/sign-in**")
    login = LoginPage(page)
    login.enter_username("varshnipalanikumar@gmail.com")
    login.enter_password("Varsh@1995")
    login.click_on_Login()
    page.wait_for_url("https://www.guvi.in/")
    expect(page.get_by_role("img", name="Profile", exact=True)).to_be_visible()
    page.get_by_role("img", name="Profile", exact=True).click()
    sign_out = page.locator("#signout:visible")
    expect(sign_out).to_be_visible(timeout=15000)
    sign_out.click()




