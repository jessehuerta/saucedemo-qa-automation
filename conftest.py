import pytest
from selenium import webdriver
from pages.login_page import LoginPage

@pytest.fixture
def browser():
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def authenticated_browser(browser):
    login_page = LoginPage(browser)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    return browser


