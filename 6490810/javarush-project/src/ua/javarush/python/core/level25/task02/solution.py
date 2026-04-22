from selenium import webdriver
from selenium.webdriver.common.by import By

# Створюємо екземпляр драйвера браузера
driver = webdriver.Chrome()

# Відкриваємо веб-сторінку www.example.com
driver.get("http://www.example.com")

# Шукаємо перший елемент <p> на сторінці
first_paragraph = driver.find_element(By.TAG_NAME, "p")

# Вилучаємо текст із знайденого елемента
paragraph_text = first_paragraph.text

# Виводимо текст параграфа на екран
print(paragraph_text)

# Закриваємо браузер
driver.quit()