from selenium.webdriver.common.by import By
from .base_page import BasePage

class CheckboxesPage(BasePage):
    FIRST_CHECKBOX = (By.CSS_SELECTOR, "input:first-child")
    SECOND_CHECKBOX = (By.CSS_SELECTOR, "input:last-child")

    def check_first_checkbox(self):
        if not self.find_element(self.FIRST_CHECKBOX).is_selected():
            self.click(self.FIRST_CHECKBOX)
        return self

    def uncheck_second_checkbox(self):
        if self.find_element(self.SECOND_CHECKBOX).is_selected():
            self.click(self.SECOND_CHECKBOX)
        return self

    def is_first_selected(self):
        return self.find_element(self.FIRST_CHECKBOX).is_selected()