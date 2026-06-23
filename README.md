# E-Commerce Test Automation Suite

A comprehensive test automation framework built with Python, Selenium, and pytest — covering UI automation and API testing.

## 🛠️ Tech Stack
- **Python** — Core programming language
- **Selenium WebDriver** — Browser automation
- **pytest** — Test runner and reporting
- **requests** — API testing library
- **Page Object Model** — Design pattern for maintainable tests

## 📁 Project Structure

ecommerce-test-automation/

├── pages/

│   ├── login_page.py      # POM for login page

│   └── cart_page.py       # POM for cart page

├── tests/

│   ├── test_login.py      # Login test cases

│   ├── test_cart.py       # Cart test cases

│   ├── test_logout.py     # Logout test cases

│   └── test_api.py        # API test cases

├── conftest.py            # Browser setup and fixtures

├── requirements.txt       # Project dependencies

└── README.md


## ✅ Test Coverage
### UI Tests (Selenium)
| Test | Description |
|------|-------------|
| test_valid_login | Verify login with valid credentials |
| test_invalid_login | Verify error message on wrong password |
| test_add_product_to_cart | Verify cart count increases on add |
| test_remove_product_from_cart | Verify cart badge disappears on remove |
| test_logout | Verify user is redirected to login page |

### API Tests (requests)
| Test | Description |
|------|-------------|
| test_get_users | Verify GET /users returns list with correct fields |
| test_create_post | Verify POST /posts returns 201 with correct data |
| test_delete_post | Verify DELETE /posts/1 returns 200 |

## 🚀 How to Run

### Setup
```bash
git clone https://github.com/niteshmishra0201/ecommerce-test-automation.git
cd ecommerce-test-automation
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Run All Tests
```bash
pytest tests/ -v
```

### Run Only UI Tests
```bash
pytest tests/test_login.py tests/test_cart.py tests/test_logout.py -v
```

### Run Only API Tests
```bash
pytest tests/test_api.py -v
```

## 📋 Manual Test Cases
Manual test cases covering login, cart, and logout scenarios are documented in `manual_test_cases.xlsx`

## 🌐 Test Sites
- **UI Testing:** https://www.saucedemo.com
- **API Testing:** https://jsonplaceholder.typicode.com