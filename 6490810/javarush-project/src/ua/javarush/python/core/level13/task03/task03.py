# Використання енкодера

# Напишіть програму, яка серіалізує об'єкт Python, що містить дату і час, у JSON-рядок
# з використанням користувацького кодера для перетворення об'єктів datetime у рядковий формат ISO.

# Імпортуємо модуль json для перетворення Python-об'єктів у JSON-рядок
import json

# Імпортуємо клас datetime для створення об'єкта дати і часу
from datetime import datetime


# Створюємо користувацький енкодер, успадкований від json.JSONEncoder
class DateTimeEncoder(json.JSONEncoder):
    # Перевизначаємо метод default, який викликається,
    # якщо стандартний JSON-енкодер не знає, як серіалізувати об'єкт
    def default(self, obj):
        # Перевіряємо, чи є об'єкт екземпляром datetime
        if isinstance(obj, datetime):
            # Якщо так, перетворюємо його у рядок формату ISO
            return obj.isoformat()

        # Для всіх інших типів викликаємо стандартну поведінку батьківського класу
        return super().default(obj)


# Напишіть тут ваш код

# Створюємо Python-об'єкт, який містить дату і час
data = {
    "event": "meeting",
    "datetime": datetime.now()
}

# Серіалізуємо Python-об'єкт у JSON-рядок
# cls=DateTimeEncoder вказує використовувати наш користувацький енкодер
json_string = json.dumps(data, cls=DateTimeEncoder)

# Виводимо готовий JSON-рядок на екран
print(json_string)