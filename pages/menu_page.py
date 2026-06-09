from selenium.webdriver.common.by import By

class MenuPage:

    def __init__(self, driver):
        self.driver = driver

    def click_dashboard(self):

        self.driver.find_element(
            By.XPATH,
            "//*[contains(text(),'Dashboard')]"
        ).click()

    def click_users(self):

        self.driver.find_element(
            By.XPATH,
            "//*[contains(text(),'Users')]"
        ).click()