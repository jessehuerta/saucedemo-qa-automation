from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    
    CHECKOUT_BUTTON = (By.ID, "checkout")
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
        
    def start_checkout(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CHECKOUT_BUTTON)
        ).click()


    def get_product_names(self):
        self.wait.until(EC.url_contains("/cart.html"))

        def read_product_names(driver):
            try:
                elements = driver.find_elements(
                    By.CSS_SELECTOR, '[data-test="inventory-item-name"]'
                )
                names = [element.text for element in elements]
            except StaleElementReferenceException:
                return False

            return (names,)

        (names,) = self.wait.until(
            read_product_names,
            message="Could not read cart product names",
        )
        return names