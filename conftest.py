import os
import pytest
from selenium import webdriver
from pages.login_page import LoginPage

@pytest.fixture
def browser():
    options = webdriver.ChromeOptions()
    options.add_argument("--incognito")

    if os.getenv("CI") == "true":
        options.add_argument("--headless")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)

    if os.getenv("CI") != "true":
        driver.maximize_window()

    yield driver
    driver.quit()

@pytest.fixture
def authenticated_browser(browser):
    login_page = LoginPage(browser)

    login_page.open()
    login_page.login("standard_user", "secret_sauce")

    return browser


