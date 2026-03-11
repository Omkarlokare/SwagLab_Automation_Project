from selenium.webdriver.common.by import By


class SwagLabHomePage:


    header = "//div[@class='app_logo']"

    def __init__(self,driver):
        self.driver = driver



    def getHeader(self):
        actHeader = self.driver.find_element(By.XPATH,self.header).text
        return actHeader

