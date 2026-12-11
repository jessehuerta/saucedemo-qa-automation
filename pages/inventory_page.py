from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class InventoryPage:
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
    def add_product_to_cart(self, product):
        product_button = self.wait.until(
            EC.element_to_be_clickable(
                (By.ID, f"add-to-cart-{product}")
            ),
            message=f"Add to cart button not found: {product}"
        )

        product_button.click()

        try:
            self.wait.until(
                EC.visibility_of_element_located(
                    (By.ID, f"remove-{product}")
                ),
                message=f"Remove button not visible: {product}"
            )

        except TimeoutException:
            self.driver.save_screenshot(
                f"failure_{product}.png"
            )
            raise
        
        
    def remove_product_from_cart(self, product):
        remove_button = self.wait.until(
            EC.element_to_be_clickable((By.ID, f"remove-{product}"))
            )
        remove_button.click()
        
        self.wait.until(
            EC.visibility_of_element_located((By.ID, f"add-to-cart-{product}"))
            )
        
    def open_cart(self):
        cart_link = self.wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')
                )
            )
        cart_link.click()
    
    
    def get_cart_count(self):
        cart_element = self.wait.until(
                EC.visibility_of_element_located(
                    (By.CLASS_NAME, "shopping_cart_badge")
                )
        )
        count_number = int(cart_element.text)
        
        return count_number