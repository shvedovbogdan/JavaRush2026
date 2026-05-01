# API від OpenAI

# Напишіть програму, яка використовує OpenAI API для отримання відповіді від моделі ChatGPT.

# Імпортуємо модуль requests для виконання HTTP-запиту
import requests

# Напишіть тут ваш код

try:
    # Отримуємо API-ключ від користувача
    api_key = input("Введіть OpenAI API key: ")

    # Отримуємо текст запиту від користувача
    user_message = input("Введіть повідомлення для моделі: ")

    # URL OpenAI Responses API
    url = "https://api.openai.com/v1/responses"

    # Заголовки запиту:
    # Authorization — для автентифікації
    # Content-Type — повідомляє, що ми відправляємо JSON
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    # Тіло запиту:
    # model — модель
    # input — текст користувача
    payload = {
        "model": "gpt-5.5",
        "input": user_message
    }

    # Відправляємо POST-запит до OpenAI API
    response = requests.post(url, headers=headers, json=payload)

    # Якщо сервер повернув HTTP-помилку, викликаємо виняток
    response.raise_for_status()

    # Перетворюємо відповідь із JSON у Python-словник
    data = response.json()

    # Пробуємо дістати текст відповіді
    # У багатьох прикладах quickstart використовується output_text
    if "output_text" in data:
        print("Відповідь моделі:", data["output_text"])
    else:
        # Запасний варіант: просто виводимо всю відповідь цілком
        print("Відповідь API:", data)

except requests.exceptions.RequestException as error:
    # Якщо сталася мережева або HTTP-помилка
    print("Помилка запиту:", error)

except KeyError as error:
    # Якщо у відповіді немає очікуваного ключа
    print("Помилка обробки відповіді:", error)