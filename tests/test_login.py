import pytest
from pages.login_page import LoginPage
from config import settings

def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.load(settings.BASE_URL)
    login_page.login(settings.USERNAME, settings.PASSWORD)
    print(driver.current_url)
    assert "orange" in driver.current_url
