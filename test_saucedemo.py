import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def setup():
    # Setări pentru a rula Chrome fără interfață grafică (Headless) în GitHub Actions
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(10)
    driver.maximize_window()
    yield driver
    driver.quit()

def test_saucedemo_login_and_add_to_cart(setup):
    driver = setup
    # 1. Open Website
    driver.get("https://www.saucedemo.com/")

    # 2. Login
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Assert Login Successful
    assert "inventory.html" in driver.current_url

    # 3. Add product to cart
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    # Assert Cart badge updated
    cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert cart_badge.text == "1"