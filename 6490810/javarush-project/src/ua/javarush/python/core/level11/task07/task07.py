# Використання пакета requests.

# Використайте пакет requests для виконання GET-запиту до API.
# Виконайте наступні кроки:
# Встановіть пакет requests за допомогою pip.
# Використайте пакет requests для виконання GET-запиту до API, наприклад, до https://jsonplaceholder.typicode.com.
# Виведіть на екран результат запиту.

# Напишіть тут ваш код

import requests

# URL адреса API (отримаємо список тестових постів)
url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    # Виконуємо GET-запит
    response = requests.get(url)

    # Перевіряємо, чи запит успішний (код 200)
    if response.status_code == 200:
        # Перетворюємо відповідь у формат JSON (словник Python)
        data = response.json()

        print("Запит успішний!")
        print(f"Заголовок поста: {data['title']}")
        print("-" * 20)
        print(f"Повний результат: {data}")
    else:
        print(f"Помилка! Статус-код: {response.status_code}")

except Exception as e:
    print(f"Виникла помилка при запиті: {e}")