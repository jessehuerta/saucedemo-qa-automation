from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait



class CheckoutPage:
    TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')
    FINISH_BUTTON = (By.ID, "finish")
    COMPLETE_HEADER = (By.CSS_SELECTOR, '[data-test="complete-header"]')

    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 10)

    def get_title(self):
        title = self.wait.until(
            EC.visibility_of_element_located(self.TITLE)
        )
        return title.text
    
    def is_title_displayed(self, expected_title):
        return self.wait.until(
            EC.text_to_be_present_in_element(
            self.TITLE, expected_title
            )
        )
    
    def fill_information(self, first_name, last_name, postal_code):
        self.wait.until(
            EC.visibility_of_element_located(self.FIRST_NAME)
            ).send_keys(first_name)
        
        self.wait.until(
            EC.visibility_of_element_located(self.LAST_NAME)
            ).send_keys(last_name)

        self.wait.until(
            EC.visibility_of_element_located(self.POSTAL_CODE)
            ).send_keys(postal_code)

    def click_continue(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CONTINUE_BUTTON)
            ).click()

    def get_error_message(self):
        error = self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)
            )
        return error.text
    def click_finish(self):
        self.wait.until(
            EC.element_to_be_clickable(self.FINISH_BUTTON)
            ).click()

    def get_confirmation_message(self):
        header = self.wait.until(
            EC.visibility_of_element_located(self.COMPLETE_HEADER)
            )
        return header.text