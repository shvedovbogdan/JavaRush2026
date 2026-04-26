# Використання декодера

# Напишіть програму, яка десеріалізує JSON-рядок в об'єкт Python з використанням
# користувацького декодера для перетворення рядків ISO в об'єкти datetime.

# Імпортуємо модуль json для роботи з JSON-рядками
import json

# Імпортуємо клас datetime для перетворення рядка дати у datetime-об'єкт
from datetime import datetime


# Створюємо користувацький декодер
# Ця функція буде викликатися для кожного словника,
# який json.loads() відновлює з JSON-рядка
def datetime_decoder(obj):
    # Перевіряємо, чи є в словнику ключ "datetime"
    if "datetime" in obj:
        # Перетворюємо ISO-рядок у справжній об'єкт datetime
        obj["datetime"] = datetime.fromisoformat(obj["datetime"])

    # Повертаємо оновлений словник
    return obj


# Напишіть тут ваш код

# Створюємо JSON-рядок, у якому дата і час записані у форматі ISO
json_string = '{"event": "meeting", "datetime": "2026-04-26T23:04:00"}'

# Десеріалізуємо JSON-рядок у Python-об'єкт
# object_hook=datetime_decoder каже json.loads() використовувати наш декодер
data = json.loads(json_string, object_hook=datetime_decoder)

# Виводимо весь десеріалізований об'єкт
print(data)

# Окремо виводимо значення поля datetime
# Тут уже буде не рядок, а справжній об'єкт datetime
print(data["datetime"])