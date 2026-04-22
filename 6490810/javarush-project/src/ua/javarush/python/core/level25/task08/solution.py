from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.common.exceptions import WebDriverException

# URL для переходу
URL = "https://www.example.com"

# Інструкції по встановленню для Chrome
CHROME_INSTALL_INSTRUCTIONS = """
Не вдалося запустити Chrome. Можлива причина — несумісність версій Chrome і ChromeDriver.
Переконайтеся, що Chrome встановлений і його версія сумісна з ChromeDriver.
1. Щоб знайти версію Chrome, відкрийте Chrome і перейдіть в 'Налаштування' -> 'Про Chrome'.
2. Завантажте сумісну версію ChromeDriver звідси: https://sites.google.com/chromium.org/driver/
3. Переконайтеся, що драйвер знаходиться в PATH або вкажіть його шлях при ініціалізації драйвера.
"""

CHROME_DOWNLOAD_INSTRUCTIONS = """
Проблема з встановленням ChromeDriver.
1. Переконайтеся, що у вас є доступ в Інтернет для автоматичного встановлення.
2. Якщо проблема не вирішується, завантажте ChromeDriver вручну з https://sites.google.com/chromium.org/driver/
3. Помістіть драйвер в PATH або вкажіть шлях при запуску програми.
"""

# Інструкції по встановленню для Firefox
FIREFOX_INSTALL_INSTRUCTIONS = """
Не вдалося запустити Firefox. Можлива причина — несумісність версій Firefox і GeckoDriver.
Переконайтеся, що Firefox встановлений і його версія сумісна з GeckoDriver.
1. Щоб знайти версію Firefox, відкрийте Firefox і перейдіть в 'Довідка' -> 'Про Firefox'.
2. Завантажте сумісну версію GeckoDriver звідси: https://github.com/mozilla/geckodriver/releases
3. Переконайтеся, що драйвер знаходиться в PATH або вкажіть його шлях при ініціалізації драйвера.
"""

FIREFOX_DOWNLOAD_INSTRUCTIONS = """
Проблема з встановленням GeckoDriver.
1. Переконайтеся, що у вас є доступ в Інтернет для автоматичного встановлення.
2. Якщо проблема не вирішується, завантажте GeckoDriver вручну з https://github.com/mozilla/geckodriver/releases
3. Помістіть драйвер в PATH або вкажіть шлях при запуску програми.
"""

def setup_chrome():
    """Ініціалізація ChromeDriver з обробкою помилок та інструкцією по встановленню драйвера."""
    try:
        service = ChromeService(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        print("Chrome успішно запущено.")
        return driver
    except WebDriverException as e:
        print("Помилка при запуску Chrome:", e)
        print(CHROME_INSTALL_INSTRUCTIONS)
    except Exception as e:
        print("Помилка при встановленні ChromeDriver:", e)
        print(CHROME_DOWNLOAD_INSTRUCTIONS)
    return None

def setup_firefox():
    """Ініціалізація GeckoDriver з обробкою помилок та інструкцією по встановленню драйвера."""
    try:
        service = FirefoxService(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service)
        print("Firefox успішно запущено.")
        return driver
    except WebDriverException as e:
        print("Помилка при запуску Firefox:", e)
        print(FIREFOX_INSTALL_INSTRUCTIONS)
    except Exception as e:
        print("Помилка при встановленні GeckoDriver:", e)
        print(FIREFOX_DOWNLOAD_INSTRUCTIONS)
    return None

def main():
    # Спроба запуску Chrome
    driver = setup_chrome()

    # Якщо Chrome недоступний, спробуємо запустити Firefox
    if not driver:
        driver = setup_firefox()

    # Перехід на сайт та завершення роботи браузера
    if driver:
        try:
            driver.get(URL)
            print("Успішно відкрита сторінка:", URL)
        finally:
            driver.quit()
            print("Браузер закрито.")
    else:
        print("Не вдалося запустити ні Chrome, ні Firefox. Перевірте встановлення драйверів і браузерів.")

main()