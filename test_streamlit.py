from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


SPEED = 4  


print("Opening browser...")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.maximize_window()


print("Opening Streamlit dashboard...")
driver.get("http://localhost:8501")
time.sleep(SPEED)

print("Dashboard loaded successfully")
time.sleep(SPEED)


print("Scrolling down...")
driver.execute_script("window.scrollTo(0, 500);")
time.sleep(SPEED)


print("Finding and clicking buttons...")
buttons = driver.find_elements(By.XPATH, "//button")

for i, btn in enumerate(buttons):
    try:
        print(f"Clicking button {i+1}...")
        btn.click()
        time.sleep(SPEED)
    except:
        print(f"Could not click button {i+1}")
        time.sleep(2)


print("Entering data into input fields...")
inputs = driver.find_elements(By.XPATH, "//input")

for i, inp in enumerate(inputs):
    try:
        print(f"Typing in input field {i+1}...")
        inp.clear()
        inp.send_keys("Test Data")
        time.sleep(SPEED)
    except:
        print(f"Could not type in input {i+1}")
        time.sleep(2)


print("Scrolling to bottom...")
driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(SPEED)


print("Testing completed. Closing browser...")
time.sleep(SPEED)

driver.quit()