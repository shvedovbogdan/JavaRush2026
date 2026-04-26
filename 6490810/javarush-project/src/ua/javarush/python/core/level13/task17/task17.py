# Google Maps API

# Напишіть програму, яка використовує Google Maps API для отримання координат
# (широта і довгота) за вказаною адресою.

# Імпортуємо модуль requests для виконання HTTP-запитів
import requests

# Напишіть тут ваш код

try:
    # Зберігаємо API-ключ Google Maps.
    # Сюди потрібно підставити свій реальний ключ.
    api_key = "YOUR_API_KEY"

    # Адреса, для якої потрібно отримати координати.
    address = "1600 Amphitheatre Parkway, Mountain View, CA"

    # URL Geocoding API.
    # Саме цей endpoint використовується для перетворення адреси у координати.
    url = "https://maps.googleapis.com/maps/api/geocode/json"

    # Параметри запиту:
    # address — адреса для пошуку,
    # key — ваш API-ключ.
    params = {
        "address": address,
        "key": api_key
    }

    # Відправляємо GET-запит до Google Maps Geocoding API
    response = requests.get(url, params=params)

    # Перетворюємо відповідь сервера з JSON у Python-словник
    data = response.json()

    # Перевіряємо статус відповіді від API.
    # Якщо статус "OK", значить координати знайдені успішно.
    if data["status"] == "OK":
        # Беремо перший знайдений результат
        result = data["results"][0]

        # Дістаємо вкладений словник з координатами
        location = result["geometry"]["location"]

        # Отримуємо широту
        latitude = location["lat"]

        # Отримуємо довготу
        longitude = location["lng"]

        # Виводимо координати у зручному форматі
        print("Широта:", latitude)
        print("Довгота:", longitude)
    else:
        # Якщо API не повернуло успішний статус,
        # виводимо сам статус для діагностики
        print("Помилка API:", data["status"])

except requests.exceptions.RequestException as error:
    # Якщо сталася помилка мережі або HTTP-запиту,
    # виводимо повідомлення про помилку
    print("Помилка запиту:", error)

except KeyError as error:
    # Якщо у відповіді немає очікуваного ключа,
    # виводимо повідомлення про проблему в структурі JSON
    print("Помилка обробки JSON-відповіді:", error)