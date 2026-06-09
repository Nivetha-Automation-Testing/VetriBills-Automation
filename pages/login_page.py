from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    def select_admin(self):
        self.driver.find_element(
            By.XPATH,
            "//label[contains(.,'Admin')]"
        ).click()

    def select_manager(self):
        self.driver.find_element(
            By.XPATH,
            "//label[contains(.,'Manager')]"
        ).click()

    def select_cashier(self):
        self.driver.find_element(
            By.XPATH,
            "//label[contains(.,'Cashier')]"
        ).click()

    def select_inventory_manager(self):
        self.driver.find_element(
            By.XPATH,
            "//label[contains(.,'Inventory Manager')]"
        ).click()

    def select_branch(self, branch_name):

        branch = Select(
            self.driver.find_element(
                By.ID,
                "branch"
            )
        )

        branch.select_by_visible_text(branch_name)

    def enter_username(self, username):

        self.driver.find_element(
            By.ID,
            "username"
        ).clear()

        self.driver.find_element(
            By.ID,
            "username"
        ).send_keys(username)

    def enter_password(self, password):

        self.driver.find_element(
            By.ID,
            "password"
        ).clear()

        self.driver.find_element(
            By.ID,
            "password"
        ).send_keys(password)

    def click_login(self):

        self.driver.find_element(
            By.XPATH,
            "//button[contains(text(),'Login')]"
        ).click()