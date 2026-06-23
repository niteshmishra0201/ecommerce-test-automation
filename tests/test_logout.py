from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage

def test_logout(driver):
    # Step 1 - Login first
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")
    
    # Step 2 - Click menu button
    wait = WebDriverWait(driver, 10)
    menu_btn = wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn")))
    menu_btn.click()
    
    # Step 3 - Wait until logout link is clickable then click
    logout_link = wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link")))
    logout_link.click()
    
    # Step 4 - Wait for URL to change and verify login page
    wait.until(EC.url_to_be("https://www.saucedemo.com/"))
    assert driver.current_url == "https://www.saucedemo.com/"