# Відправка POST-запиту

# Напишіть програму, яка відправляє POST-запит з JSON-даними на URL та обробляє отриману JSON-відповідь.

# Імпортуємо бібліотеку requests для виконання HTTP-запитів
import requests

# Напишіть тут ваш код

# Зберігаємо URL, на який будемо надсилати POST-запит
url = "https://httpbin.org/post"

# Створюємо словник з даними, які будемо відправляти у форматі JSON
payload = {
    "name": "Bogdan",
    "age": 25,
    "status": "student"
}

# Відправляємо POST-запит на сервер
# Параметр json=payload автоматично:
# 1) перетворює словник у JSON
# 2) додає правильний заголовок Content-Type: application/json
response = requests.post(url, json=payload)

# Перетворюємо JSON-відповідь сервера у Python-словник
data = response.json()

# Виводимо отриману відповідь на екран
print(data)