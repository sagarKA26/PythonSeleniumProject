from selenium import webdriver
from selenium.webdriver.common.by import By

class loginpage:
    txtbox_email_xpath = "//input[@id='input-email']"
    txtbox_password_xpath ="//input[@id='input-password']"
    click_login_xpath="//input[@value='Login']"

    def __init__(self,driver):
        self.driver=driver

    def setEmail(self, email):
        txtemail = self.driver.find_element(By.XPATH, self.txtbox_email_xpath)
        txtemail.clear()
        txtemail.send_keys(email)

    def setPassword(self, password):
        txtpassword = self.driver.find_element(By.XPATH, self.txtbox_password_xpath)
        txtpassword.clear()
        txtpassword.send_keys(password)

    def click_login(self):
        self.driver.find_element(By.XPATH, self.click_login_xpath).click()