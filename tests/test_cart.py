from pages.login_page import LoginPage
from pages.cart_page import CartPage

def test_add_product_to_cart(driver):
    # Login first
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")
    
    # Add product to cart
    cart_page = CartPage(driver)
    cart_page.add_first_product_to_cart()
    
    # Verify cart count is 1
    assert cart_page.get_cart_count() == "1"

def test_remove_product_from_cart(driver):
    # Login first
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")
    
    # Add product to cart first
    cart_page = CartPage(driver)
    cart_page.add_first_product_to_cart()
    
    # Go to cart and remove product
    cart_page.go_to_cart()
    cart_page.remove_product_from_cart()
    
    # Verify cart badge disappears
    assert cart_page.is_cart_badge_visible() == False