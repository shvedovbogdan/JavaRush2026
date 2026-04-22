from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Це саме завантажить потрібну версію ChromeDriver і запустить її
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("http://www.example.com")
print(driver.title)
driver.quit()