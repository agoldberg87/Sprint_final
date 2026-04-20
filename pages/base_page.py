from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.action_chains import ActionChains
import urls
import time

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.base_url = urls.BASE_URL

    def find_element(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.presence_of_element_located(locator)
        )

    def fill_field(self, locator, text):
        element = self.find_element(locator)
        element.send_keys(text)

    def click_element(self, locator, timeout=5):
        element = WebDriverWait(self.driver, timeout).until(
            expected_conditions.element_to_be_clickable(locator)
        )
        element.click()

    def is_visible(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.visibility_of_element_located(locator)
        )

    def find_elements(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.presence_of_all_elements_located(locator)
        )
    
    def is_clickable(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            expected_conditions.element_to_be_clickable(locator)
        )

    def get_text(self, locator, timeout=5):
        element = self.find_element(locator, timeout)
        return element.text
    
    def hover_element(self, locator, timeout=5):
        element = self.find_element(locator, timeout)
        action = ActionChains(self.driver).move_to_element(element)
        action.perform()

    def setTimeout(self, delay):
        time.sleep(delay)

    def scroll_to_element(self, locator, timeout=5):
        element = self.find_element(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def is_element_active(self, locator, timeout=5):
        element = self.find_element(locator, timeout)
        return "active" in element.get_attribute("class")