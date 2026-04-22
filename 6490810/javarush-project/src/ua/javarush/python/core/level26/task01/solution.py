from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Встановлення та налаштування веб-драйвера Chrome
driver_service = Service(ChromeDriverManager().install())

# Ініціалізація браузера з використанням Selenium


# Відкриття вказаної веб-сторінки