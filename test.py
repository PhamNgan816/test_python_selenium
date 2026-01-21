from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time
import pytest

# Sửa lại tên hàm cho đúng chính tả: environment_Setup
@pytest.fixture()
def environment_Setup():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.get("https://www.thetestingworld.com/testings/")
    driver.maximize_window()
    
    yield driver # Trả driver cho hàm test
    
    # Nhớ chạy pytest với tham số -s để dùng được input()
    input("Nhấn Enter trong Terminal để đóng trình duyệt...")
    driver.quit()

def test_verify_registration(environment_Setup):
    driver = environment_Setup # Nhận driver từ fixture
    
    # Sửa 'Lable' thành 'label'
    driver.find_element(By.XPATH, "//label[text()='Login']").click()
    
    driver.find_element(By.NAME, "_txtUserName").send_keys("test")
    driver.find_element(By.NAME, "_txtPassword").send_keys("test")
    
    # Sửa lỗi thiếu dấu ngoặc đơn ở 'Login'
    driver.find_element(By.XPATH, "//input[@type='submit' and @value='Login']").click()

    # Các bước sau
    driver.find_element(By.XPATH, "//a[contains(text(), 'My Account')]").click()
    driver.find_element(By.XPATH, "//a[contains(text(), 'Update')]").click()
    time.sleep(10)