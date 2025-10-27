from selenium import webdriver
from selenium.webdriver.common.by import By
class Homepage:
    button_myaccount_xpath = "//span[text() ='My Account']"
    click_register_xpath = "//a[text() ='Register']"
    click_loginPage_xpath="//a[normalize-space()='Login']"

    def __init__(self,driver):
        self.driver=driver

    def select_myaccount(self):
        self.driver.find_element(By.XPATH, self.button_myaccount_xpath).click()

    def click_register(self):
        self.driver.find_element(By.XPATH, self.click_register_xpath).click()

    def click_loginPage(self):
        self.driver.find_element(By.XPATH,self.click_loginPage_xpath).click()