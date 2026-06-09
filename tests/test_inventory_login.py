from pages.login_page import LoginPage

def test_inventory_login(driver):

    login = LoginPage(driver)

    login.select_inventory_manager()

    login.select_branch("B-01")   

    login.enter_username("admin")

    login.enter_password("admin@123")

    login.click_login()

    assert "dashboard" in driver.current_url.lower()