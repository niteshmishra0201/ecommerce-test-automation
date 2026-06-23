from selenium.webdriver.common.by import By

class CartPage:
    
    # Locators
    ADD_TO_CART_BUTTON = (By.CSS_SELECTOR, "[data-test='add-to-cart-sauce-labs-backpack']")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_ICON = (By.CSS_SELECTOR, ".shopping_cart_link")
    REMOVE_BUTTON = (By.CSS_SELECTOR, "[data-test='remove-sauce-labs-backpack']")

    
    def __init__(self, driver):
        self.driver = driver
    
    def add_first_product_to_cart(self):
        self.driver.find_element(*self.ADD_TO_CART_BUTTON).click()
    
    def get_cart_count(self):
        return self.driver.find_element(*self.CART_BADGE).text
    
    def go_to_cart(self):
        self.driver.find_element(*self.CART_ICON).click()
    
    def remove_product_from_cart(self):
        self.driver.find_element(*self.REMOVE_BUTTON).click()
    
    def is_cart_badge_visible(self):
        try:
            self.driver.find_element(*self.CART_BADGE)
            return True
        except:
            return False