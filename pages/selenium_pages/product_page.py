"""Page object for a Demoblaze product detail page."""
from selenium.webdriver.common.by import By

from .base_page import BasePage


class ProductPage(BasePage):
    ADD_TO_CART = (By.XPATH, "//a[normalize-space()='Add to cart']")

    def add_to_cart(self) -> str:
        """Click 'Add to cart' and return the confirmation alert text."""
        self.click(self.ADD_TO_CART)
        return self.accept_alert()
