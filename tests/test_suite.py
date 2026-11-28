import pytest
from pages.login_page import LoginPage
from pages.checkboxes_page import CheckboxesPage
from pages.add_remove_page import AddRemovePage



def test_successful_login(browser):
    page = LoginPage(browser).open("/login")
    page.login("tomsmith", "SuperSecretPassword!")
    assert "You logged into a secure area!" in page.get_flash_message()

def test_invalid_password(browser):
    page = LoginPage(browser).open("/login")
    page.login("tomsmith", "WrongPassword")
    assert "Your password is invalid!" in page.get_flash_message()

def test_empty_fields(browser):
    page = LoginPage(browser).open("/login")
    page.login("", "")
    assert "Your username is invalid!" in page.get_flash_message()

def test_logout(browser):
    page = LoginPage(browser).open("/login")
    page.login("tomsmith", "SuperSecretPassword!")
    # В этой версии LoginPage нет метода logout, поэтому используем локатор напрямую (упрощенно)
    browser.find_element("xpath", "//a[@class='button secondary radius']").click()
    assert "You logged out of the secure area!" in page.get_flash_message()



def test_check_checkbox(browser):
    page = CheckboxesPage(browser).open("/checkboxes")
    page.check_first_checkbox()
    assert page.is_first_selected() is True

def test_uncheck_second_checkbox(browser):
    page = CheckboxesPage(browser).open("/checkboxes")
    page.uncheck_second_checkbox()
    
    assert page.find_element(page.SECOND_CHECKBOX).is_selected() is False



def test_add_element(browser):
    page = AddRemovePage(browser).open("/add_remove_elements/")
    page.add_element()
    assert page.get_delete_buttons_count() == 1

def test_delete_element(browser):
    page = AddRemovePage(browser).open("/add_remove_elements/")
    page.add_element().delete_element()
    assert page.get_delete_buttons_count() == 0

def test_add_multiple_elements(browser):
    page = AddRemovePage(browser).open("/add_remove_elements/")
    page.add_element().add_element().add_element()
    assert page.get_delete_buttons_count() == 3


def test_intentionally_failing(browser):
    """Этот тест падает, чтобы проверить скриншот в HTML-отчете"""
    page = LoginPage(browser).open("/login")
    page.login("wrong", "wrong")
    assert "This message will not appear!" in page.get_flash_message()