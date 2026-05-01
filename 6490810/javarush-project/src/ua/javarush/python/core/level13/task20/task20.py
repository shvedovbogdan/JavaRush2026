# Google Cloud Vision API

# Напишіть програму, яка використовує Google Cloud Vision API для аналізу зображення
# та розпізнавання об'єктів.
#
# Write a program that uses the Google Cloud Vision API to analyze an image
# and detect objects.

# Імпортуємо модуль requests для HTTP-запитів
# Import the requests module for HTTP requests
import requests

# Імпортуємо модуль base64 для кодування зображення у base64
# Import the base64 module to encode the image into base64
import base64

# Напишіть тут ваш код
# Write your code here

try:
    # Сюди потрібно вставити свій API key Google Cloud.
    # You need to place your Google Cloud API key here.
    #
    # Ключ можна отримати в Google Cloud Console.
    # You can get the key in Google Cloud Console.
    #
    # Увага: отримання ключа або використання API може бути платним.
    # Note: getting the key or using the API may be paid.
    api_key = "YOUR_API_KEY"

    # Шлях до зображення, яке будемо аналізувати
    # Path to the image that will be analyzed
    image_path = "image.jpg"

    # URL для запиту до Google Cloud Vision API
    # URL for the Google Cloud Vision API request
    url = f"https://vision.googleapis.com/v1/images:annotate?key={api_key}"

    # Відкриваємо зображення у бінарному режимі та читаємо його вміст
    # Open the image in binary mode and read its contents
    with open(image_path, "rb") as image_file:
        image_content = image_file.read()

    # Кодуємо зображення у base64 та перетворюємо байти у звичайний рядок
    # Encode the image to base64 and convert bytes to a regular string
    encoded_image = base64.b64encode(image_content).decode("utf-8")

    # Формуємо JSON-тіло запиту
    # Build the JSON request body
    payload = {
        "requests": [
            {
                "image": {
                    "content": encoded_image
                },
                "features": [
                    {
                        # LABEL_DETECTION шукає загальні об'єкти / категорії на зображенні
                        # LABEL_DETECTION finds general objects / categories in the image
                        "type": "LABEL_DETECTION",
                        "maxResults": 10
                    }
                ]
            }
        ]
    }

    # Відправляємо POST-запит до Vision API
    # Send a POST request to the Vision API
    response = requests.post(url, json=payload)

    # Якщо сервер повернув HTTP-помилку, викликаємо виняток
    # Raise an exception if the server returned an HTTP error
    response.raise_for_status()

    # Перетворюємо JSON-відповідь у Python-словник
    # Convert the JSON response into a Python dictionary
    data = response.json()

    # Отримуємо список знайдених об'єктів / міток
    # Get the list of detected objects / labels
    annotations = data["responses"][0].get("labelAnnotations", [])

    # Якщо щось знайдено — виводимо результати
    # If something was detected, print the results
    if annotations:
        print("Розпізнані об'єкти:")
        print("Detected objects:")

        for item in annotations:
            # Назва мітки
            # Label name
            description = item["description"]

            # Ймовірність / рівень впевненості
            # Confidence score
            score = item["score"]

            print(f"{description} - {score:.2f}")
    else:
        # Якщо об'єкти не знайдені
        # If no objects were detected
        print("Об'єкти не знайдені.")
        print("No objects detected.")

except FileNotFoundError:
    # Якщо файл зображення не знайдено
    # If the image file was not found
    print("Файл зображення не знайдено.")
    print("Image file not found.")

except requests.exceptions.RequestException as error:
    # Якщо сталася помилка HTTP-запиту або мережі
    # If an HTTP or network request error occurred
    print("Помилка запиту:", error)
    print("Request error:", error)

except KeyError as error:
    # Якщо структура JSON-відповіді не така, як очікувалося
    # If the JSON response structure is not what was expected
    print("Помилка обробки відповіді:", error)
    print("Response parsing error:", error)