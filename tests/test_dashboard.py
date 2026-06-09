from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def test_admin_login(driver):

    login = LoginPage(driver)

    login.select_admin()
    login.enter_username("admin")
    login.enter_password("admin@123")
    login.click_login()

    print("Current URL:", driver.current_url)

    dashboard = DashboardPage(driver)

    assert dashboard.dashboard_visible()