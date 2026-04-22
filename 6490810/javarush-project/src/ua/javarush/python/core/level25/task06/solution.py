from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager  # Встановіть бібліотеку webdriver_manager для зручного керування драйвером

# Визначаємо URL, який потрібно відкрити
url = "https://www.example.com"

# Автоматична установка відповідної версії ChromeDriver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# Перехід на вказану сторінку
driver.get(url)

# Очікування для перевірки, що сторінка завантажилась
driver.implicitly_wait(5)

# Закриття браузера
driver.quit()