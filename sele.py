import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 
from selenium.webdriver.support.select import Select
import random,string
from selenium.common.exceptions import NoAlertPresentException
import pandas as pd



#step:1 launch the browser
driver = webdriver.Chrome()  

#step:2 negativate browser
driver.get("http://127.0.0.1:5000/")

#step:3 to max_window 
driver.maximize_window()
time.sleep(2)


#step6: to click register btn
reg_link = WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((By.XPATH,"/html/body/form/a"))
)
reg_link.click()
print("Register link clicked is successfully")
time.sleep(2)

def random_email():
    emai_cre = ''.join(random.choices(string.ascii_lowercase + string.digits, k = 8))
    return f"{emai_cre}.@gmail.com"

# def random_user():
#     user_crt = ''.join(random.choices(string.ascii_uppercase + string.ascii_lowercase + string.digits, k = 8))
#     return user_crt

# def random_pass():
#     specials = "!@#$%^&*()_+-=[]{}|;:,.<>?/"
#     digits = string.digits
#     lowers = string.ascii_lowercase
#     uppers = string.ascii_uppercase

#     # Rule 1: First character uppercase
#     first_char = random.choice(uppers)

#     # Ensure at least 1 special and 1 digit
#     special_char = random.choice(specials)
#     digit_char = random.choice(digits)
   
#     # Remaining characters (5 left for total 8)
#     remaining_chars = ''.join(random.choices(lowers + uppers + digits + specials, k=5))

#     # Shuffle everything except first char
#     middle = list(remaining_chars + special_char + digit_char )
#     random.shuffle(middle)

#     return first_char + ''.join(middle)


email_id = random_email()
# user = random_user()
# pas = random_pass()


#step7: add the register form"
username = driver.find_element(By.ID,"username").send_keys("Username008")
password = driver.find_element(By.ID,"password").send_keys("Kqwrqwr!34") 
email = driver.find_element(By.ID,"email").send_keys(email_id)  


#step:4 to interacting the login_btn
reg_btn_sub = WebDriverWait(driver, 10).until( 
    
    EC.element_to_be_clickable((By.CLASS_NAME,"register"))
)
reg_btn_sub.click()
print("register button submit is successfully")
time.sleep(2)


# step4: to fill the empty box
driver.find_element(By.ID,"username").send_keys("Username008") 
driver.find_element(By.ID,"password").send_keys("Kqwrqwr!34") 


#step:4 to interacting the login_btn 
login_btn_sub = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CLASS_NAME,"btn"))
)
login_btn_sub.click()
print("login button clicked is successfully") 
time.sleep(2)

# Click the add_link
add_link = WebDriverWait(driver,10).until( 
    EC.element_to_be_clickable((By.XPATH,"/html/body/div/p[1]/a")) 
)
add_link.click()
print("Add link clicked is successfully") 
time.sleep(2)
try:
    alert = driver.switch_to.alert
    print("Alert text:", alert.text)
    alert.accept()   # close the alert
    print("Alert closed")
except NoAlertPresentException:
    print("No alert open")


# def random_name():
#     name_crt = ''.join(random.choices(string.ascii_uppercase[0] + string.ascii_lowercase, k = 8))
#     return name_crt

# def random_reg():
#     reg_crt = ''.join(random.choices(string.digits, k = 3 ))
#     return reg_crt

# name = random_name()
# register  = random_reg()

# to fill the empty box
driver.find_element(By.ID,"name").send_keys("Rravi") 
driver.find_element(By.ID,"reg_no").send_keys(899) 
driver.find_element(By.ID,"tamil").send_keys(92) 
driver.find_element(By.ID,"english").send_keys(87) 
driver.find_element(By.ID,"maths").send_keys(90) 
driver.find_element(By.ID,"science").send_keys(69) 
driver.find_element(By.ID,"social").send_keys(67) 

# to click submit button
add_btn_sub = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CLASS_NAME,"btn"))
)
add_btn_sub.click()
print("Submit button clicked is successfully")
time.sleep(2)

table = driver.find_element(By.TAG_NAME,"table")
rows = driver.find_elements(By.TAG_NAME,"tr")

data = []
for row in rows:
    cols = row.find_elements(By.TAG_NAME, "td")
    cols_text = [col.text for col in cols]
    if cols_text:   # skip header
        cols_text = cols_text[:-2] 
        data.append(cols_text)

# Convert to DataFrame
df = pd.DataFrame(data, columns=[
    "ID", "Name", "Register Number", "Tamil", "English",
    "Maths", "Science", "Social Science", "Total",
    "Average"
])

# Save to Excel
df.to_excel("students_data_2.xlsx", index=False)

print("Data scraped")






# to click the edit link

edit_link = WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((By.XPATH,"/html/body/div/table/tbody/tr[3]/td[11]/a"))
)
edit_link.click()
print("Edit link clicked is successfully")
time.sleep(2)


# to edit the record

maths_edit = driver.find_element(By.ID,"maths")
science_edit = driver.find_element(By.ID,"science")
social_edit = driver.find_element(By.ID,"social") 

maths_edit.clear()
science_edit.clear()
social_edit.clear()

maths_edit.send_keys(90)
science_edit.send_keys(56)
social_edit.send_keys(76)

update_btn_sub = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CLASS_NAME,"btn"))
)
update_btn_sub.click()
print("Update button clicked is successfully")
time.sleep(2)


# to click the delete link

delete_link = WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((By.XPATH,"/html/body/div/table/tbody/tr[5]/td[12]/a"))
)
delete_link.click()
print("Delete link clicked is successfully")
time.sleep(2) 


# to click the search link

search_link = WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((By.XPATH,"/html/body/div/p[2]/a"))
)
search_link.click()
print("Search link clicked is successfully")
time.sleep(2) 

# to select the option
reg_no = driver.find_element(By.ID,"reg")
expression = Select(reg_no)
expression.select_by_index(3)
time.sleep(2)

#to enter the register to search
driver.find_element(By.ID,"reg_search").send_keys(322) 
time.sleep(2)


# to select the option
marks_sub = driver.find_element(By.ID,"marks")
expression = Select(marks_sub)
expression.select_by_index(3)
time.sleep(2)

#to select the option
marks_sele = driver.find_element(By.ID,"marks_condition")
expression = Select(marks_sele)
expression.select_by_index(3)
time.sleep(2)

# to enter the marks
driver.find_element(By.ID,"marks_search").send_keys(70) 
time.sleep(2)

submit_btn_sub = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CLASS_NAME,"btn"))
)
submit_btn_sub.click()
print("Submit button clicked is successfully")
time.sleep(2)


# to cliack GO_back link

go_back_link = WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((By.XPATH,"/html/body/div/p[1]/a"))
)
go_back_link.click()
print("Go back link clicked is successfully")
time.sleep(2) 



# to click the logout link 

logout_link = WebDriverWait(driver,10).until(
    EC.element_to_be_clickable((By.XPATH,"/html/body/div/a[2]"))
)
logout_link.click()
print("Logout link clicked is successfully")
time.sleep(2) 
