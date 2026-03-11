
from selenium import webdriver
from selenium.webdriver.common.by import By


class LogInPage:

    username = "//input[@type='text']"
    password = "//input[@type='password']"
    login = "//input[@type='submit']"

    def __init__(self,driver):
        self.driver = driver

    def enterUserName(self, unValue):
        self.driver.find_element(By.XPATH, self.username).send_keys(unValue)

    def enterPassword(self,pwdValue):
        self.driver.find_element(By.XPATH, self.password).send_keys(pwdValue)

    def clickOnLogin(self):
        self.driver.find_element(By.XPATH, self.login).click()
