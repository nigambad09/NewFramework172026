from selenium.webdriver.common.by import By
from  tests.test_login import LoginPage

class AdminPage:
    def __init__(self,driver):
        self.driver = driver
        self.admin = (By.XPATH,"//span[@class='oxd-userdropdown-tab']")
        self.username = (By.XPATH,"(//input[@class='oxd-input oxd-input--active'])[2]")

    def admin_page(self,username):
        self.driver.find_element(*self.admin).click()
        self.driver.find_element(*self.username).send_keys(username)