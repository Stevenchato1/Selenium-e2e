"""Page object for the Demoblaze home page: header, login modal, categories and product grid."""
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .base_page import BasePage


class HomePage(BasePage):
    LOGIN_LINK = (By.ID, "login2")
    LOGIN_USERNAME = (By.ID, "loginusername")
    LOGIN_PASSWORD = (By.ID, "loginpassword")
    LOGIN_SUBMIT = (By.XPATH, "//button[@onclick='logIn()']")
    WELCOME_USER = (By.ID, "nameofuser")
    CART_LINK = (By.ID, "cartur")
    PRODUCT_TITLES = (By.CSS_SELECTOR, "#tbodyid .card-title a")

    def open(self, url: str):
        self.driver.get(url)
        self.visible(self.LOGIN_LINK)

    def login(self, username: str, password: str):
        self.click(self.LOGIN_LINK)
        self.visible(self.LOGIN_USERNAME).send_keys(username)
        self.driver.find_element(*self.LOGIN_PASSWORD).send_keys(password)
        self.click(self.LOGIN_SUBMIT)
        # On success Demoblaze reloads the whole page; on failure it shows an alert.
        # Wait for either, so the next step never touches elements from the old page.
        reload_wait = WebDriverWait(
            self.driver, self.wait._timeout,
            ignored_exceptions=(NoSuchElementException, StaleElementReferenceException),
        )
        outcome = reload_wait.until(
            lambda d: "alert" if EC.alert_is_present()(d)
            else ("ok" if "Welcome" in d.find_element(*self.WELCOME_USER).text else False)
        )
        if outcome == "alert":
            raise AssertionError(f"Login rejected by Demoblaze: {self.accept_alert()}")
        self.wait.until(EC.presence_of_element_located(self.PRODUCT_TITLES))

    def welcome_text(self) -> str:
        """Wait until the header shows 'Welcome <user>' (filled in by JavaScript after login)."""
        self.wait.until(lambda d: "Welcome" in d.find_element(*self.WELCOME_USER).text)
        return self.driver.find_element(*self.WELCOME_USER).text

    def select_category(self, name: str):
        self.click((By.XPATH, f"//div[contains(@class,'list-group')]//a[normalize-space()='{name}']"))
        # The grid is rebuilt by JavaScript; wait until at least one card is rendered.
        self.wait.until(EC.presence_of_element_located(self.PRODUCT_TITLES))

    def product_count(self) -> int:
        return len(self.driver.find_elements(*self.PRODUCT_TITLES))

    def open_product(self, name: str):
        self.click((By.XPATH, f"//div[@id='tbodyid']//h4/a[normalize-space()='{name}']"))

    def open_cart(self):
        self.click(self.CART_LINK)
