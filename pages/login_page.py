from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)   
        
    def open(self):
        self.driver.get("https://www.saucedemo.com/")
        
    def login(self, username, password):
        username_field = self.wait.until(
                EC.presence_of_element_located(
                    (By.ID, "user-name")
                )
            )
        
        username_field.send_keys(username)
        
        password_field = self.wait.until(
                EC.presence_of_element_located(
                    (By.ID, "password")
                )
            )
        
        password_field.send_keys(password)
        
        login_button = self.wait.until(
                EC.element_to_be_clickable(
                    (By.ID, "login-button")
                )
            )
        login_button.click()
        