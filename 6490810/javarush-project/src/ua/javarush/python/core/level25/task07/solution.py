from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
from selenium.common.exceptions import WebDriverException

url = "https://www.example.com"
driver = None

try:
    service = Service(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service)
    driver.get(url)
    driver.implicitly_wait(5)

except WebDriverException as e:
    print("Помилка при запуску GeckoDriver:", e)
    print("Перевірте, що версії Firefox і GeckoDriver сумісні.")

finally:
    if driver:
        driver.quit()