# Виконання GET-запиту з використанням http.client

# Напишіть програму, яка виконує GET-запит на сервер, читає та виводить відповідь.
# Програма повинна обробляти можливі помилки.

# Напишіть тут ваш код
import http.client
import ssl


def run_task():
    # 1. Налаштовуємо хост та шлях
    # JSONPlaceholder — ідеальний безкоштовний сервер для тестів
    host = "jsonplaceholder.typicode.com"
    path = "/posts/1"

    # 2. Вирішуємо проблему з SSL сертифікатами на Windows
    # Створюємо контекст, який не перевірятиме сертифікати (SSL: CERTIFICATE_VERIFY_FAILED)
    context = ssl._create_unverified_context()

    conn = None

    try:
        # 3. Встановлюємо HTTPS з'єднання з нашим контекстом
        conn = http.client.HTTPSConnection(host, context=context)

        # 4. Відправляємо GET-запит
        conn.request("GET", path)

        # 5. Отримуємо та читаємо відповідь
        response = conn.getresponse()

        # Виводимо статус (наприклад, 200 OK)
        print(f"Статус відповіді: {response.status} {response.reason}")

        # Читаємо байти та декодуємо їх у текст UTF-8
        data = response.read().decode("utf-8")

        print("Отримані дані:")
        print(data)

    except Exception as e:
        # 6. Обробка помилок (якщо немає інтернету або сервер лежить)
        print(f"Сталася помилка при виконанні запиту: {e}")

    finally:
        # 7. Закриваємо з'єднання, щоб не "підвішувати" ресурси на Starlight
        if conn:
            conn.close()


if __name__ == "__main__":
    run_task()