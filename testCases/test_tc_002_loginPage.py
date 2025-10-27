import os
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pageObjects.loginPage import loginpage
from pageObjects.HomePage import Homepage
import time
from utilities.customLogger import LogGen
from utilities.readProperties import ReadConfig


class TestRegisterPage:
    logger = LogGen.loggen() # for logging
    baseURL = ReadConfig.getApplicationURL()  # get value from .ini file


    def test_register(self):
        serv_obj = Service("C:\\Drivers\\chromedriver-win64\\chromedriver.exe")
        self.logger.info("test started")
        self.driver = webdriver.Chrome(service=serv_obj)
        self.driver.get(self.baseURL)
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

        self.hp=Homepage(self.driver)
        self.logger.info("login")
        self.hp.select_myaccount()
        self.hp.click_loginPage()
        self.lp =loginpage(self.driver)
        self.lp.setEmail("sagar@gmail.com")
        self.lp.setPassword("12345")
        self.logger.info("click on login")
        self.lp.click_login()
        self.logger.info("test finished")
        time.sleep(3)
        self.driver.close()