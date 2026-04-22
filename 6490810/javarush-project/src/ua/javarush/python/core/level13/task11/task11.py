# Використання проксі-сервера з модулем requests

# Напишіть програму, яка відправляє GET-запит через проксі-сервер з використанням бібліотеки requests.

# Напишіть тут ваш код

import requests


def run_proxy_task():
    # 1. Створюємо словник з налаштуваннями проксі-сервера
    # Примітка: Використовуємо публічний HTTP проксі для прикладу
    proxies = {
        "http": "http://10.10.1.10:3128",
        "https": "http://10.10.1.10:1080",
    }

    # URL для перевірки (повертає твою поточну IP-адресу)
    url = "https://httpbin.org/ip"

    try:
        # 2. Відправляємо GET-запит, передаючи словник proxies
        # Також додаємо timeout, щоб програма не "зависла" на поганому проксі
        response = requests.get(url, proxies=proxies, timeout=5)

        # 3. Перевіряємо статус відповіді
        response.raise_for_status()

        # 4. Виводимо вміст відповіді на екран
        print("Статус-код:", response.status_code)
        print("Вміст відповіді (твоя IP через проксі):")
        print(response.text)

    except requests.exceptions.ProxyError:
        print("Помилка: Не вдалося з'єднатися з проксі-сервером.")
    except requests.exceptions.RequestException as e:
        print(f"Сталася помилка при виконанні запиту: {e}")


if __name__ == "__main__":
    run_proxy_task()