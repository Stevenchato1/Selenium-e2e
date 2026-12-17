"""Facade used by the Behave steps: hides Selenium details behind business actions."""
from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait

from .cart_page import CartPage
from .home_page import HomePage
from .product_page import ProductPage


class SeleniumApp:
    def __init__(self, base_url: str, headless: bool, timeout: int):
        self.base_url = base_url
        self.headless = headless
        self.timeout = timeout
        self.driver = None

    def start(self):
        options = Options()
        if self.headless:
            options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")
        # Needed when Chrome runs as root inside a Jenkins container or agent.
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

        # Selenium Manager resolves a matching chromedriver automatically (needs internet on first run).
        self.driver = webdriver.Chrome(options=options)
        self.home = HomePage(self.driver, self.timeout)
        self.product = ProductPage(self.driver, self.timeout)
        self.cart = CartPage(self.driver, self.timeout)

    def stop(self):
        if self.driver is not None:
            self.driver.quit()

    def screenshot(self, path: Path):
        self.driver.save_screenshot(str(path))

    def open_home(self):
        self.home.open(self.base_url)

    def login(self, username: str, password: str):
        self.home.login(username, password)

    def welcome_text(self) -> str:
        return self.home.welcome_text()

    def select_category(self, name: str):
        self.home.select_category(name)

    def product_count(self) -> int:
        return self.home.product_count()

    def add_product_to_cart(self, product: str) -> str:
        self.home.open_product(product)
        return self.product.add_to_cart()

    def open_cart(self):
        self.home.open_cart()

    def cart_contains(self, product: str, timeout_seconds: int | None = None) -> bool:
        wait = WebDriverWait(self.driver, timeout_seconds or self.timeout)
        try:
            wait.until(lambda d: product in self.cart.product_names())
            return True
        except TimeoutException:
            return False

    def remove_product(self, product: str):
        self.cart.delete(product)
        # Demoblaze deletes asynchronously; wait until the row disappears before asserting.
        WebDriverWait(self.driver, self.timeout).until(
            lambda d: product not in self.cart.product_names()
        )
