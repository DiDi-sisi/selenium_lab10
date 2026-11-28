import pytest
import os
from selenium import webdriver
from config import Config

SCREENSHOTS_DIR = "screenshots"
REPORTS_DIR = "reports"


os.makedirs(SCREENSHOTS_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

@pytest.fixture(scope="function")
def browser():
    if Config.BROWSER_NAME.lower() == "firefox":
        driver = webdriver.Firefox()
    elif Config.BROWSER_NAME.lower() == "edge":
        driver = webdriver.Edge()
    else:
        driver = webdriver.Chrome()
        
    driver.implicitly_wait(Config.TIMEOUT)
    driver.set_window_size(1280, 800)
    yield driver
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:

        browser = item.funcargs.get("browser")
        if browser:
            screenshot_path = os.path.join(SCREENSHOTS_DIR, f"FAIL_{item.name}.png")
            browser.save_screenshot(screenshot_path)
            

            if hasattr(rep, "extra"):
                import base64
                with open(screenshot_path, "rb") as image_file:
                    encoded_string = base64.b64encode(image_file.read()).decode()
                rep.extra.append({
                    "name": "screenshot",
                    "format": "image",
                    "content": f"data:image/png;base64,{encoded_string}"
                })