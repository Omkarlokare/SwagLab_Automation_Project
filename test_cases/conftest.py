import pytest
from pygments.lexer import default
from selenium import webdriver



def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="Chrome")

@pytest.fixture()
def browser(request):
    return request.config.getoption("--browser")


@pytest.fixture
def initializeBrowser(browser):
    browser= browser.lower()
    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    elif browser == "edge":
        driver = webdriver.Edge()

    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()

    return driver
