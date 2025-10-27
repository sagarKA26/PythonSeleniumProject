
from selenium.webdriver.common.by import By

class AccountRegistrationPage():
    #Locators

    txtbox_fname_xpath ="//input[@name='firstname']"
    txtbox_lname_xpath ="//input[@name='lastname']"
    txtbox_email_xpath ="//input[@name='email']"
    txtbox_telephone_xpath ="//input[@name='telephone']"
    txtbox_password_xpath ="//input[@name='password']"
    txtbox_confirm_password_xpath ="//input[@name='confirm']"
    click_yes_xpath ="//label[text()='Yes']"
    click_agree_xpath ="//input[@name='agree']"
    button_continue_xpath ="//input[@type='submit']"
    txt_xpath ="//h1[normalize-space()='Your Account Has Been Created!']"

    #constructor
    def __init__(self, driver):  # ✅ add this
        self.driver = driver

    # action methods


    def setFirstname(self, fname):
        txtfname= self.driver.find_element(By.XPATH, self.txtbox_fname_xpath)
        txtfname.clear()
        txtfname.send_keys(fname)

    def setLastname(self, lname):
        txtlname = self.driver.find_element(By.XPATH, self.txtbox_lname_xpath)
        txtlname.clear()
        txtlname.send_keys(lname)

    def setEmail(self, email):
        txtemail = self.driver.find_element(By.XPATH, self.txtbox_email_xpath)
        txtemail.clear()
        txtemail.send_keys(email)

    def setTelephone(self, telephone):
        numtelephone = self.driver.find_element(By.XPATH, self.txtbox_telephone_xpath)
        numtelephone.clear()
        numtelephone.send_keys(telephone)

    def setPassword(self, password):
        txtpassword = self.driver.find_element(By.XPATH, self.txtbox_password_xpath)
        txtpassword.clear()
        txtpassword.send_keys(password)

    def setConfirmPassword(self, password):
        txtconfirmpassword = self.driver.find_element(By.XPATH, self.txtbox_confirm_password_xpath)
        txtconfirmpassword.clear()
        txtconfirmpassword.send_keys(password)

    def click_yes(self):
        self.driver.find_element(By.XPATH, self.click_yes_xpath).click()

    def click_agree(self):
        self.driver.find_element(By.XPATH, self.click_agree_xpath).click()

    def click_continue(self):
        self.driver.find_element(By.XPATH,self.button_continue_xpath).click()

    def confirmationmsg(self):
        try:
            return self.driver.find_element(By.XPATH, self.txt_xpath).text
        except:
            None