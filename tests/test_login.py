# from selenium.webdriver.common.by import By

# def test_valid_login(driver):
#     # Step 1 - Open the website
#     driver.get("https://www.saucedemo.com")
    
#     # Step 2 - Enter username
#     driver.find_element(By.ID, "user-name").send_keys("standard_user")
    
#     # Step 3 - Enter password
#     driver.find_element(By.ID, "password").send_keys("secret_sauce")
    
#     # Step 4 - Click login button
#     driver.find_element(By.ID, "login-button").click()
    
#     # Step 5 - Verify we reached the products page
#     assert "inventory" in driver.current_url


# def test_Invalid_login(driver):
#     #step-1 -Open the website 
#     driver.get("https://www.saucedemo.com")

#     #step-2 - Enter Username
#     driver.find_element(By.ID , "user-name").send_keys("standard_user")

#     #step-3 - Enter wrong password
#     driver.find_element(By.ID, "password").send_keys("wrong-password")

#     # Step 4 - Click login button
#     driver.find_element(By.ID, "login-button").click()

#     # Step 5 - Verify error message appears
#     error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
#     assert "Username and password do not match" in error.text



# code afte Login_page.py

from pages.login_page import LoginPage

def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")
    assert "inventory" in driver.current_url

def test_invalid_login(driver):
    login_page = LoginPage(driver)
    login_page.login("standard_user", "wrong_password")
    error = login_page.get_error_message()
    assert "Username and password do not match" in error