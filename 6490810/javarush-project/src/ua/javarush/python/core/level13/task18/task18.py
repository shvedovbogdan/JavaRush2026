# OpenWeatherMap API

# Напишіть програму, яка використовує OpenWeatherMap API для отримання поточної погоди в зазначеному місті.

# Імпортуємо модуль requests для виконання HTTP-запитів
import requests

# Напишіть тут ваш код

try:
    # API-ключ OpenWeatherMap.
    # Сюди потрібно підставити свій реальний ключ.
    api_key = "YOUR_API_KEY"

    # Назва міста, для якого будемо отримувати погоду.
    # Тут місто вводить користувач, тому воно є вхідним параметром.
    city = input("Введіть назву міста: ")

    # URL для отримання поточної погоди
    url = "https://api.openweathermap.org/data/2.5/weather"

    # Параметри запиту:
    # q — назва міста
    # appid — API-ключ
    # units=metric — температура у градусах Цельсія
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    # Відправляємо GET-запит до OpenWeatherMap API
    response = requests.get(url, params=params)

    # Якщо сервер повернув HTTP-помилку, викликаємо виняток
    response.raise_for_status()

    # Перетворюємо JSON-відповідь у Python-словник
    data = response.json()

    # Перевіряємо, чи немає помилки на рівні самого API
    if str(data.get("cod")) == "200":
        # Дістаємо назву міста з відповіді
        city_name = data["name"]

        # Дістаємо температуру
        temperature = data["main"]["temp"]

        # Дістаємо опис погоди
        weather_description = data["weather"][0]["description"]

        # Виводимо погоду у зручному форматі
        print("Місто:", city_name)
        print("Температура:", temperature, "°C")
        print("Опис погоди:", weather_description)
    else:
        # Якщо API повернуло помилку, виводимо її повідомлення
        print("Помилка API:", data.get("message", "Невідома помилка"))

except requests.exceptions.RequestException as error:
    # Якщо сталася мережева або HTTP-помилка
    print("Помилка запиту:", error)

except KeyError as error:
    # Якщо у JSON-відповіді немає очікуваного ключа
    print("Помилка обробки відповіді:", error)