# Виконання POST-запиту з використанням http.client

# Напишіть програму, яка виконує POST-запит на сервер з передачею даних і виводить відповідь.
# Програма повинна обробляти можливі помилки.

# Напишіть тут ваш код

import http.client
import ssl
import json


def run_post_task():
    # 1. Дані, які ми хочемо відправити (у форматі словника)
    payload = {
        "title": "Мій пост",
        "body": "Привіт з Starlight!",
        "userId": 1
    }

    # Перетворюємо словник у JSON-рядок
    json_payload = json.dumps(payload)

    # 2. Налаштовуємо хост та заголовки
    host = "jsonplaceholder.typicode.com"
    headers = {"Content-type": "application/json; charset=UTF-8"}

    # 3. Вирішуємо проблему з SSL сертифікатами
    context = ssl._create_unverified_context()

    conn = None

    try:
        # 4. Створюємо з'єднання
        conn = http.client.HTTPSConnection(host, context=context)

        # 5. Відправляємо POST-запит з даними
        conn.request("POST", "/posts", body=json_payload, headers=headers)

        # 6. Отримуємо та виводимо відповідь
        response = conn.getresponse()
        print(f"Статус: {response.status} {response.reason}")

        data = response.read().decode("utf-8")
        print("Відповідь сервера (створений об'єкт):")
        print(data)

    except Exception as e:
        print(f"Сталася помилка з'єднання: {e}")

    finally:
        # 7. Закриваємо з'єднання
        if conn:
            conn.close()


if __name__ == "__main__":
    run_post_task()