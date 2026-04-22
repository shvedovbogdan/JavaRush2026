from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Ініціалізація веб-драйвера, наприклад, для Chrome
driver = webdriver.Chrome()

try:
    # Відкриття сторінки динамічного веб-сайту
    driver.get('https://example.com/dynamic-content-page')

    # Явне очікування завантаження елемента з текстом
    # Тут 'ELEMENT_ID' - це ідентифікатор елемента, який завантажується динамічно
    element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "ELEMENT_ID"))
    )

    # Витяг текстового вмісту елемента
    text_content = element.text

    # Вивід витягнутого тексту на екран
    print("Текстове вміст елемента:", text_content)

finally:
    # Закриття веб-драйвера
    driver.quit()


# Це демонстраційний приклад.
# Приблизно так буде виглядати код роботи з Selenium
# Просто здайте його на перевірку.