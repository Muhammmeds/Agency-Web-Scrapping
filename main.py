from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


options = webdriver.ChromeOptions()
options.add_argument("--incognito")

service = Service(executable_path="./chromedriver")
driver = webdriver.Chrome(service=service, options=options)


try:
    driver.get('https://online.thebestconnection.co.uk/login/')
except Exception as e:
    print(e)



# selections

def find_element_by_id(id):
    return driver.find_element(By.ID , id)

def find_element_by_css_selector(css_selector):
    return driver.find_element(By.CSS_SELECTOR , css_selector)






cookies_alert = find_element_by_css_selector("span.far.fa-times-circle.fa-fw") 
if cookies_alert:
    cookies_alert.click()



email_input = find_element_by_id('inputEmail')
password_input = find_element_by_id('inputPasswd')

# email goes here
email_input.send_keys('your-email')

# password goes here
password_input.send_keys('your-password')
next_button = find_element_by_css_selector('input.btn.btn-best[value="Next"]')
next_button.click()
time.sleep(1)

input_question = find_element_by_id('inputQuestion')

# input question goes here
input_question.send_keys('input question')
login_button = find_element_by_css_selector('input.btn.btn-best[value="Log In"]')
login_button.click()
time.sleep(1)


view_payslips = find_element_by_css_selector('div.d-none.d-md-block > a:nth-of-type(5)')
view_payslips.click()

time.sleep(1)


view_new_payslips = find_element_by_css_selector('a.mx-auto.btn.btn-best')

original_window = driver.current_window_handle

view_new_payslips.click()

WebDriverWait(driver, 5).until(EC.number_of_windows_to_be(2))

for handle in driver.window_handles:
    if handle != original_window:
        driver.switch_to.window(handle)
        break


net_pay = find_element_by_id('netPay')
print(f'£ {net_pay.text}')

time.sleep(10)

driver.quit()