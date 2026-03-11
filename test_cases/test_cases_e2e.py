import json
import time

import pytest
from page_classes.LoginPage import LogInPage
from page_classes.HomePage import SwagLabHomePage
from Utility.customLogger import LogGen
from Utility.readingProperties import ReadConfig
from Utility.ScreenshotUtility import ScreenshotUtility


# test_data_path = "./TestData/TestData.json"
# with open(test_data_path) as data:
#     test_data = json.load(data)
#     test_list = test_data ["testdata"]

class Test_swagLabLogin():

    logger = LogGen.loggen()

    # @pytest.mark.parametrize("TestData", test_list)
    def test_TC1_LoginWithValidData(self,initializeBrowser):
        driver = initializeBrowser

        logInPage = LogInPage(driver)
        logInPage.enterUserName(ReadConfig.getAppCred("App Credentials","username"))
        self.logger.info("User Name Entered")
        logInPage.enterPassword(ReadConfig.getAppCred("App Credentials","password"))
        self.logger.info("Password Entered")
        logInPage.clickOnLogin()
        self.logger.info("Clicked on login button")
        time.sleep(1)


        homePage = SwagLabHomePage(driver)
        actHeader = homePage.getHeader()
        expHeader = "Swag Labs"
        if actHeader == expHeader:
            self.logger.info("--act & Exp header name matched--")
            assert True

        else:
            self.logger.info("--act & Exp header name mis-matched--")
            ScreenshotUtility.captureSS(driver, "test_TC1_LoginWithValidData")
            assert False

