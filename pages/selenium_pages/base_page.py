"""Base page object for Selenium: shared waits and JavaScript alert handling."""
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    """Helpers shared by every Demoblaze page object."""

    def __init__(self, driver: WebDriver, timeout: int):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator, attempts: int = 3):
        """Click, retrying if the page re-renders the element between finding and clicking it."""
        for attempt in range(attempts):
            try:
                self.wait.until(EC.element_to_be_clickable(locator)).click()
                return
            except StaleElementReferenceException:
                if attempt == attempts - 1:
                    raise

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def accept_alert(self) -> str:
        """Accept the next JavaScript alert and return its text (Demoblaze reports results with alerts)."""
        alert = self.wait.until(EC.alert_is_present())
        message = alert.text
        alert.accept()
        return message
