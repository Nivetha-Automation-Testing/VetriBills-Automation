class DashboardPage:

    def __init__(self, driver):
        self.driver = driver

    def dashboard_visible(self):

        current_url = self.driver.current_url.lower()

        return "dashboard" in current_urlad