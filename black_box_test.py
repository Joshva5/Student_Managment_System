from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import unittest
import HtmlTestRunner
from selenium.common.exceptions import NoAlertPresentException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 
from selenium.webdriver.support.select import Select

url = "http://127.0.0.1:5000"


class student_manage(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        cls.driver.maximize_window()


    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()


    def test_01_register_user(self):
        driver = self.driver
        driver.get(url + "/register")
        time.sleep(5)

        driver.find_element(By.ID,"username").send_keys("Christy@890")
        driver.find_element(By.ID,"password").send_keys("Christy@890")
        driver.find_element(By.ID,"email").send_keys("Christy@890@gmail.com")
        driver.find_element(By.ID,"reg_no").click()
        time.sleep(5)


        self.assertIn("login",driver.current_url,"registration is completed ")



    def test_02_register_user_existing_username(self):
        driver = self.driver
        driver.get(url + "/register")
        time.sleep(5)

        driver.find_element(By.ID,"username").send_keys("Testuser85")
        driver.find_element(By.ID,"password").send_keys("Testuser@085")
        driver.find_element(By.ID,"email").send_keys("testuser8@gmail.com")
        driver.find_element(By.ID,"reg_no").click()
        time.sleep(5)


        alert_text = ""
        try:
            WebDriverWait(driver, 5).until(EC.alert_is_present()) 
            alert = driver.switch_to.alert
            alert_text = alert.text
            print("Alert text:", alert_text)
            alert.accept() 
        except NoAlertPresentException:
            print("No alert present")

        self.assertIn("Username or Email already registered", alert_text)

    
    def test_03_register_user_existing_gmail(self):
        driver = self.driver
        driver.get(url + "/register")
        time.sleep(5)

        driver.find_element(By.ID,"username").send_keys("Testuser@85")
        driver.find_element(By.ID,"password").send_keys("Testuser@085")
        driver.find_element(By.ID,"email").send_keys("testuser85@gmail.com")
        driver.find_element(By.ID,"reg_no").click()
        time.sleep(5)

        alert_text = ""
        try:
            WebDriverWait(driver, 5).until(EC.alert_is_present()) 
            alert = driver.switch_to.alert
            alert_text = alert.text
            print("Alert text:", alert_text)
            alert.accept() 
        except NoAlertPresentException:
            print("No alert present")

        self.assertIn("Username or Email already registered", alert_text)



    def test_04_register_emptyfield(self):
        driver = self.driver
        driver.get(url + "/register")
        time.sleep(5)

        driver.find_element(By.ID,"username").clear()
        driver.find_element(By.ID,"password").clear()
        driver.find_element(By.ID,"email").clear()
        driver.find_element(By.ID,"reg_no").click()
        time.sleep(5)

        alert_text = ""
        try:
            WebDriverWait(driver, 5).until(EC.alert_is_present()) 
            alert = driver.switch_to.alert
            alert_text = alert.text
            print("Alert text:", alert_text)
            alert.accept() 
        except NoAlertPresentException:
            print("No alert present")


        self.assertIn("Enter the Username",alert_text)  
        self.assertIn("/register", driver.current_url, "Page redirected despite empty fields")

# ----------------------   LOGIN TESTCASES    ---------------------------------
    
    def test_05_login_correct(self):
        driver = self.driver
        driver.get(url + "/login")
        time.sleep(5)

        
        driver.find_element(By.ID,"username").send_keys("sivakumar_0")
        driver.find_element(By.ID,"password").send_keys("Sivakumar_0")
        driver.find_element(By.ID,"submit").click()

        self.assertIn("/view",driver.current_url)



    def test_06_login_invalid_username(self):
        driver = self.driver
        driver.get(url + "/login")
        time.sleep(5)

        driver.find_element(By.ID,"username").send_keys("ram")
        driver.find_element(By.ID,"password").send_keys("Sivakumar_0")
        driver.find_element(By.ID,"submit").click()

        alert_text = ""
        try:
            WebDriverWait(driver, 5).until(EC.alert_is_present()) 
            alert = driver.switch_to.alert
            alert_text = alert.text
            print("Alert text:", alert_text)
            alert.accept() 
        except NoAlertPresentException:
            print("No alert present")

        self.assertIn("Go to Registration", alert_text)


    def test_07_login_empty_username(self):
        driver = self.driver
        driver.get(url + "/login")
        time.sleep(5)

        
        driver.find_element(By.ID,"username").clear()
        driver.find_element(By.ID,"password").clear()
        driver.find_element(By.ID,"submit").click()

        self.assertIn("/login",driver.current_url)





#-------------------------- ADD STUDENT MARKS -------------------------------

    def test_08_add_new_student(self):
        driver = self.driver

        driver.get(url + "/login")
        time.sleep(5)

        
        driver.find_element(By.ID,"username").send_keys("sivakumar_0")
        driver.find_element(By.ID,"password").send_keys("Sivakumar_0")
        driver.find_element(By.ID,"submit").click()


        driver.get(url + "/add")
        time.sleep(5)

        alert_text = ""
        try:
            WebDriverWait(driver,5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            alert_text = alert.text
            print("Alert text:", alert.text)
            alert.accept()   
            print("Alert closed")
        except NoAlertPresentException:
            print("No alert open")
        
      

        driver.find_element(By.ID,"name").send_keys("Bharath")
        driver.find_element(By.ID,"reg_no").send_keys("009")
        driver.find_element(By.ID,"tamil").send_keys("89")
        driver.find_element(By.ID,"english").send_keys("90")
        driver.find_element(By.ID,"maths").send_keys("90")
        driver.find_element(By.ID,"science").send_keys("78")
        driver.find_element(By.ID,"social").send_keys("89")
        driver.find_element(By.ID,"submit").click()



        self.assertIn("/view",driver.current_url)
        

    def test_09_view_reset(self):

        driver = self.driver
        driver.get(url + "/add")
        time.sleep(5)

        alert_text = ""
        try:
            WebDriverWait(driver,5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            alert_text = alert.text
            print("Alert text:", alert.text)
            alert.accept()   
            print("Alert closed")
        except NoAlertPresentException:
            print("No alert open")

        driver.find_element(By.ID,"name").send_keys("siva")
        driver.find_element(By.ID,"reg_no").send_keys("411")
        driver.find_element(By.ID,"tamil").send_keys("89")
        driver.find_element(By.ID,"english").send_keys("90")
        driver.find_element(By.ID,"maths").send_keys("90")
        driver.find_element(By.ID,"science").send_keys("78")
        driver.find_element(By.ID,"social").send_keys("89")
        driver.find_element(By.ID,"reset").click()

        self.assertIn("/add",driver.current_url)


    def test_10_view_duplicate_name(self):
        driver = self.driver
        driver.get(url + "/add")
        time.sleep(4)

        try:
            WebDriverWait(driver,5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            print("Alert text:", alert.text)
            alert.accept()   
            print("Alert closed")
        except NoAlertPresentException:
            print("No alert open")

        driver.find_element(By.ID,"name").send_keys("siva")
        driver.find_element(By.ID,"reg_no").send_keys("411")
        driver.find_element(By.ID,"tamil").send_keys("89")
        driver.find_element(By.ID,"english").send_keys("90")
        driver.find_element(By.ID,"maths").send_keys("90")
        driver.find_element(By.ID,"science").send_keys("78")
        driver.find_element(By.ID,"social").send_keys("89")
        driver.find_element(By.ID,"submit").click()

        alert_text = ""
        try:
            WebDriverWait(driver,5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            alert_text = alert.text
            print("Alter text: " ,alert_text)
            alert.accept()
        except NoAlertPresentException:
            print(" No alter present")


        self.assertIn("Register number is already registered",alert_text)


    def test_11_view_empty(self):
        driver = self.driver
        driver.get(url + "/add")
        time.sleep(4)
        try:
            WebDriverWait(driver,5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            print("Alert text:", alert.text)
            alert.accept()   
            print("Alert closed")
        except NoAlertPresentException:
            print("No alert open")


       
        driver.find_element(By.ID,"name").send_keys("king")
        driver.find_element(By.ID,"reg_no").send_keys("58")
        driver.find_element(By.ID,"tamil").send_keys("89")
        driver.find_element(By.ID,"english").send_keys("")
        driver.find_element(By.ID,"maths").send_keys("90")
        driver.find_element(By.ID,"science").send_keys("78")
        driver.find_element(By.ID,"social").send_keys("89")
        driver.find_element(By.ID,"submit").click()

        alert_text = ""
        try:
            WebDriverWait(driver,5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            alert_text = alert.text
            print("Alert Text:" , alert_text)
            alert.accept()
        except:
            print("NO alert present")



        self.assertIn("The following marks must be between 0 and 100: ENGLISH",alert_text)


# ----------------------------- VIEW PAGE -----------------------------------
   
    def test_12_view_data(self):
        driver = self.driver
        driver.get(url + "/login")
        time.sleep(5)

        
        driver.find_element(By.ID,"username").send_keys("sivakumar_0")
        driver.find_element(By.ID,"password").send_keys("Sivakumar_0")
        driver.find_element(By.ID,"submit").click()

        self.assertIn("/view",driver.current_url)

    
    def test_13_view_logout(self):
        driver =  self.driver
        driver.get(url + "/login")
        time.sleep(5)


        driver.find_element(By.ID,"username").send_keys("sivakumar_0")
        driver.find_element(By.ID,"password").send_keys("Sivakumar_0")
        driver.find_element(By.ID,"submit").click()
        driver.find_element(By.LINK_TEXT,"LOGOUT").click()

        self.assertIn("/login",driver.current_url)


#------------------------EDIT DATA ---------------------------------------

    def test_14_edit_update(self):
        driver = self.driver
        driver.get(url + "/login")
        time.sleep(5)

        
        driver.find_element(By.ID,"username").send_keys("sivakumar_0")
        driver.find_element(By.ID,"password").send_keys("Sivakumar_0")
        driver.find_element(By.ID,"submit").click()

        driver.get(url +"/edit/46")
        name = driver.find_element(By.ID,"name")
        name.clear()
        name.send_keys("Naveen")
        tamil = driver.find_element(By.ID,"tamil")
        tamil.clear()
        tamil.send_keys("95")
        driver.find_element(By.ID,"update").click()


        self.assertIn("/view",driver.current_url)
       

    def test_15_edit_mark(self):
        driver = self.driver
        driver.get(url +"/edit/50")
        time.sleep(5)

        tamil = driver.find_element(By.ID,"tamil")
        tamil.clear()
        tamil.send_keys("120")
        driver.find_element(By.ID,"update").click()
        time.sleep(3)
        alert_text = ""
        try:
            WebDriverWait(driver,5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            alert_text = alert.text
            print("Alert Text:" , alert_text)
            alert.accept()
        except:
            print("NO alert present")



        self.assertIn("The following marks must be between 0 and 100: TAMIL",alert_text)
       
# #--------------------------DELETE DATA---------------------------------------------

    def test_16_delete_single_data(self):
        driver =self.driver
        driver.get(url + "/delete/63")
        time.sleep(3)

        self.assertIn("/view",driver.current_url)

#--------------------------SEARCH DATA-----------------------------------------------------------

    def test_17_search_data(self):
        driver = self.driver
        driver.get(url + "/search")
        time.sleep(3)

        select_web = driver.find_element(By.ID,"reg")
        sel_reg = Select(select_web)
        sel_reg.select_by_value("greater_than")

        driver.find_element(By.ID,"reg_search").send_keys("56")

       
        select_web = driver.find_element(By.ID,"marks")
        sel_mark = Select(select_web)
        sel_mark.select_by_value("english")

        select_web = driver.find_element(By.ID,"marks_condition")
        sel_condition = Select(select_web)
        sel_condition.select_by_value("greater_than")        

        driver.find_element(By.ID,"marks_search").send_keys("65")

        button = driver.find_element(By.XPATH,"//button[@type = 'submit']")
        button.click()

        self.assertIn("/search",driver.current_url)

       
           


if __name__ == "__main__":
    unittest.main(
        testRunner=HtmlTestRunner.HTMLTestRunner(
            output="reports",
            report_title="Student Management System Test Report"
        )
    )

