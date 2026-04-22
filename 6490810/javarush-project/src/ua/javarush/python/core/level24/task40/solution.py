import requests
import requests_cache
import logging

# Налаштування логування
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Налаштування кешування з requests-cache (час життя кешу 90 секунд)
requests_cache.install_cache('comments_cache', expire_after=90)

# URL для запиту коментарів
url = "https://jsonplaceholder.typicode.com/comments"

# Виконуємо запит до API з перевіркою кешу
try:
    response = requests.get(url)

    # Перевіряємо, чи були дані отримані з кешу
    if response.from_cache:
        logging.info("Дані отримано з кешу.")
    else:
        logging.info("Дані отримано з сервера.")

    # Перевіряємо наявність HTTP помилок
    response.raise_for_status()
    comments = response.json()

except requests.exceptions.RequestException as e:
    logging.error(f"Помилка при отриманні даних: {e}")
    comments = None

# Виводимо кількість отриманих коментарів, якщо вони успішно отримані
if comments:
    print(f"Кількість отриманих коментарів: {len(comments)}")
else:
    print("Не вдалося отримати коментарі.")