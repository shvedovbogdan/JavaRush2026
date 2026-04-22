from selenium import webdriver

# Створюємо екземпляр драйвера браузера
driver = webdriver.Chrome()

# Відкриваємо сторінку www.example.com
driver.get("http://www.example.com")

# Витягаємо заголовок сторінки
title = driver.title
print("Заголовок сторінки:", title)

# Закриваємо браузер
driver.quit()