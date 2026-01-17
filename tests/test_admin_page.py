from config import settings
import pytest
from pages.admin_page import AdminPage
from pages.login_page import LoginPage


def test_admin(driver):
    lp = LoginPage(driver)
    lp.load(settings.BASE_URL)
    lp.login(settings.USERNAME,settings.PASSWORD)

    ad = AdminPage(driver)

    ad.admin_page(settings.USERNAME)

