import os
from utilities import randomeString
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pageObjects.AccountRegistrationPage import AccountRegistrationPage
from pageObjects.HomePage import Homepage
from utilities.customLogger import LogGen


class TestRegisterPage():
    logger = LogGen.loggen() # for logging


    def test_register(self):
        serv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
        self.driver = webdriver.Chrome(service=serv_obj)
        self.driver.get("https://tutorialsninja.com/demo/")
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)


        self.logger.info("**** test_001_AccountRegistration started *** ")
###create the object for pageobject class
        self.hp=Homepage(self.driver)
        self.hp.select_myaccount()
        self.hp.click_register()

        self.rp = AccountRegistrationPage(self.driver) # ✅ pass driver
        self.logger.info("Enter details")
        self.rp.setFirstname("John")
        self.rp.setLastname("Doe")
        self.email = randomeString.random_string_generator() + '@gmail.com'
        self.rp.setEmail(self.email)
        self.rp.setTelephone("12133344")
        self.rp.setPassword("12345")
        self.rp.setConfirmPassword("12345")
        self.rp.click_yes()
        self.rp.click_agree()
        self.logger.info("click on continue")
        self.rp.click_continue()
        time.sleep(4)
        self.confirmationmsg = self.rp.confirmationmsg()
        if self.confirmationmsg == "Your Account Has Been Created!":
            assert True
            self.driver.close()
        else:
            self.driver.save_screenshot(os.path.abspath(os.curdir) + "\\screenshots\\" + "test_account_reg.png")
            assert False
        self.logger.info("test_tc_001__AccountRegistration finished")