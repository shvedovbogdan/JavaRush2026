# Імпортуємо бібліотеки для роботи з Redis і виконання HTTP-запитів
import redis
import requests

# Налаштовуємо підключення до Redis
cache = redis.StrictRedis(host='localhost', port=6379, db=0, decode_responses=True)
# Ключ для зберігання даних у кеші та час життя кешу в секундах
cache_key = 'todos_cache'
cache_expiration = 120  # 120 секунд

# Перевіряємо, чи є дані в кеші Redis

if cached_data:
    print("Дані отримані з кешу.")
    todos_data = cached_data
else:
    # Виконуємо запит до API, якщо даних у кеші немає
    print("Дані отримані з сервера.")
    response = requests.get("https://jsonplaceholder.typicode.com/todos")

    if response.status_code == 200:
        # Зберігаємо дані в кеші з заданим часом життя

        todos_data = response.text
    else:
        raise Exception("Не вдалося отримати дані з сервера.")

# Виводимо дані
print(todos_data)