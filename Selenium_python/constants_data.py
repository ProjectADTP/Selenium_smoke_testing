from selenium.webdriver.common.by import By

CONFIG = {
    'base_url': [
        'https://www.saucedemo.com/',
        'login_page',
        'Login'
    ],
    'expected_inventory_url': [
        'https://www.saucedemo.com/inventory.html',
        'products_page',
        'Products'
    ],
    'expected_cart_url': [
        'https://www.saucedemo.com/cart.html',
        'cart_page',
        'Your Cart'
    ],
    'expected_checkout_step1_url': [
        'https://www.saucedemo.com/checkout-step-one.html',
        'checkout_page',
        'Checkout: Your Information'
    ],
    'expected_overview_url': [
        'https://www.saucedemo.com/checkout-step-two.html',
        'overview_page',
        'Checkout: Overview'
    ],
    'window_size': (1920, 1080),
    'screenshot_folder_name': 'Screenshots',
}


LOCATORS = {
    'login_page': {
        'title': None,
        'username': [(By.ID, 'user-name'), 'Username'],
        'password': [(By.ID, 'password'), 'Password'],
        'login_button':[ (By.ID, 'login-button'), 'Login'],
        'error_text': [(By.XPATH, "//h3[@data-test='error']"), 'Error'],
        'error_close_button': [(By.XPATH, "//button[@class='error-button']"), 'Error Close Button'],
    },
    'products_page': {
        'title': (By.CLASS_NAME, 'title'),
        'item': (By.XPATH, "//div[@data-test='inventory-item']"),
        'item_name': (By.XPATH, ".//div[@data-test='inventory-item-name']"),
        'item_price': (By.XPATH, ".//div[@data-test='inventory-item-price']"),
        'add_to_cart_button': (By.XPATH, "//button[contains(@data-test, 'add-to-cart')]"),
        'cart_link': (By.XPATH, "//a[@class='shopping_cart_link']"),
    },
    'cart_page': {
        'title': (By.CLASS_NAME, 'title'),
        'cart_item': (By.XPATH, "//div[@data-test='inventory-item']"),
        'checkout_button': (By.XPATH, "//button[@data-test='checkout']"),
    },
    'checkout_page': {
        'title': (By.CLASS_NAME, 'title'),
        'first_name':[(By.XPATH, "//input[@data-test='firstName']"), 'First Name'],
        'last_name':[(By.XPATH, "//input[@data-test='lastName']"), 'Last Name'],
        'postal_code': [(By.XPATH, "//input[@data-test='postalCode']"), 'Postal Code'],
        'continue_button':(By.XPATH, "//input[@data-test='continue']")
    },
    'overview_page': {
        'title': (By.CLASS_NAME, 'title'),
        'item': (By.XPATH, "//div[@data-test='inventory-item']"),
        'item_name': (By.XPATH, ".//div[@data-test='inventory-item-name']"),
        'item_price': (By.XPATH, ".//div[@data-test='inventory-item-price']"),
        'total_price_label': (By.XPATH, ".//div[@data-test='subtotal-label']")
    }
}


TEST_CASES = [
    {
        'name': 'Wrong_data',
        'login': 'wrong_user',
        'password': 'wrong_password',
        'expected_success': False,
        'expected_error': 'Epic sadface: Username and password do not match any user in this service'
    },
    {
        'name': 'Empty_user',
        'login': '',
        'password': 'secret_sauce',
        'expected_success': False,
        'expected_error': 'Epic sadface: Username is required'
    },
    {
        'name': 'Empty_Password',
        'login': 'standard_user',
        'password': '',
        'expected_success': False,
        'expected_error': 'Epic sadface: Password is required'
    },
    {
        'name': 'Correct_data',
        'login': 'standard_user',
        'password': 'secret_sauce',
        'expected_success': True,
    }
]