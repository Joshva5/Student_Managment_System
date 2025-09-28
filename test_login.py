from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoAlertPresentException
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import random
import string
import time
import unittest
import HtmlTestRunner
from app import app

special_characters = "!@#$%^&*()_+-=[]{}|;:,.<>?/"

def generate_unique_username():
    timestamp = int(time.time())
    return f"TestUser_{timestamp}"

def generate_unique_email():
    random_part = ''.join(random.choices(string.ascii_letters + string.digits + special_characters, k=5))
    return f"{random_part}@gmail.com"

class RegistrationLoginTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("http://127.0.0.1:5000")

    def test_1_register_invalid_user(self):
        driver = self.driver
        driver.get("http://127.0.0.1:5000/register")
        driver.find_element(By.NAME, "username").send_keys("user")
        driver.find_element(By.NAME, "email").send_keys("user@gmail.com")
        driver.find_element(By.NAME, "password").send_keys("User@1234")
        driver.find_element(By.ID, "reg_no").click()

        try:
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            print("Alert found with text:", alert.text)
            alert.accept()
        except NoAlertPresentException:
            print("No alert present.")

        self.assertIn("register", driver.current_url)

    def test_2_register_random_user(self):
        driver = self.driver
        driver.get("http://127.0.0.1:5000/register")

        unique_username = generate_unique_username()
        unique_email = generate_unique_email()

        driver.find_element(By.NAME, "username").send_keys(unique_username)
        driver.find_element(By.NAME, "email").send_keys(unique_email)
        driver.find_element(By.NAME, "password").send_keys("Newpass@08")
        driver.find_element(By.ID, "reg_no").click()

        self.assertIn("login", driver.current_url)

    def test_3_login_valid_user(self):
        driver = self.driver
        driver.get("http://127.0.0.1:5000/login")

        driver.find_element(By.NAME, "username").send_keys("JOshva@08")
        driver.find_element(By.NAME, "password").send_keys("NewPass@0805")
        driver.find_element(By.ID, "submit").click()

        self.assertIn("view", driver.current_url)

    def test_4_login_invalid_user(self):
        driver = self.driver
        driver.get("http://127.0.0.1:5000/login")
        driver.find_element(By.NAME, "username").send_keys("nwu8")
        driver.find_element(By.NAME, "password").send_keys("NewPass120")
        driver.find_element(By.ID, "submit").click()

        try:
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            print("Alert found with text:", alert.text)
            alert.accept()
        except NoAlertPresentException:
            print("No alert present.")

        self.assertIn("login", driver.current_url)

    def test_5_login_invalid_password(self):
        driver = self.driver
        driver.get("http://127.0.0.1:5000/login")
        driver.find_element(By.NAME, "username").send_keys("Newuser1@08")
        driver.find_element(By.NAME, "password").send_keys("wrongpassword456")
        driver.find_element(By.ID, "submit").click()

        try:
            WebDriverWait(driver, 5).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            print("Alert found with text:", alert.text)
            alert.accept()
        except NoAlertPresentException:
            print("No alert present.")

        self.assertIn("login", driver.current_url)

    def tearDown(self):
        self.driver.quit()


# -------------------- Flask Client Unit Tests -------------------------

class ViewPageTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
        self.ctx = app.app_context()
        self.ctx.push()
        with self.app.session_transaction() as sess:
            sess['username'] = 'admin'

    def tearDown(self):
        self.ctx.pop()

    def test_view_page_status_code(self):
        response = self.app.get('/view')
        self.assertEqual(response.status_code, 200)

    def test_view_page_contains_heading(self):
        response = self.app.get('/view')
        self.assertIn(b'Student Marklist', response.data)

class AddStudentTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
        with self.app.session_transaction() as sess:
            sess['username'] = 'admin'

    def test_add_page_loads(self):
        response = self.app.get('/add')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'STUDENT NAME', response.data)

    def test_add_form_submission_success(self):
        response = self.app.post('/add', data={
            'name': 'John Doe',
            'reg_no': '12345',
            'tamil': 85,
            'english': 90,
            'maths': 95,
            'science': 88,
            'social': 92,
            'total': '450',
            'average': '90.0'
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Student Marklist', response.data)


class EditStudentTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
        with self.app.session_transaction() as sess:
            sess['username'] = 'admin'

    def test_edit_page_loads(self):
        response = self.app.get('/edit/1')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'UPDATE THE MARKLIST', response.data)


class SearchStudentTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True
        with self.app.session_transaction() as sess:
            sess['username'] = 'admin'

    def test_search_page_loads(self):
        response = self.app.get('/search')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Student Marklist', response.data)


if __name__ == "__main__":
    unittest.main(testRunner=HtmlTestRunner.HTMLTestRunner(output='reports'))
