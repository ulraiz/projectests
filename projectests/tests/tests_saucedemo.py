"""
Простой UI-тест для SauceDemo
"""

import pytest
from playwright.sync_api import sync_playwright

def test_login_and_add_to_cart():
    """Тест: вход и добавление товара в корзину"""
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # Открыть страницу
        page.goto("https://www.saucedemo.com/")
        
        # Ввести логин и пароль
        page.fill('[data-test="username"]', "standard_user")
        page.fill('[data-test="password"]', "secret_sauce")
        
        # Нажать Login
        page.click('[data-test="login-button"]')
        
        # Проверить успешный вход
        assert page.url == "https://www.saucedemo.com/inventory.html"
        
        # Добавить товар в корзину
        page.click('[data-test="add-to-cart-sauce-labs-backpack"]')
        
        # Проверить счетчик корзины
        cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        assert cart_badge.inner_text() == "1"
        
        browser.close()
        print("✅ Тест пройден!")