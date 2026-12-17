"""Page object for the Demoblaze cart page."""
from selenium.webdriver.common.by import By

from .base_page import BasePage


class CartPage(BasePage):
    PRODUCT_NAMES = (By.XPATH, "//tbody[@id='tbodyid']/tr/td[2]")

    def product_names(self) -> list[str]:
        return [element.text for element in self.driver.find_elements(*self.PRODUCT_NAMES)]

    def delete(self, name: str):
        """Click the 'Delete' link on the row whose product name matches exactly."""
        self.click((By.XPATH, f"//tbody[@id='tbodyid']/tr[td[2][normalize-space()='{name}']]/td[4]/a"))
