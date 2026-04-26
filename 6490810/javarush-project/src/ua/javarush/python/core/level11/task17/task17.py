# Перетин імен.

# Викличте функцію sqrt вашого модуля math.
# Викличте функцію sqrt вбудованого модуля math.

# Напишіть тут ваш код

# Імпортуємо стандартний модуль math під іншим ім'ям,
# щоб не було конфлікту з нашим користувацьким модулем math.py
import math as built_in_math

# Імпортуємо модуль os для роботи зі шляхами до файлів
import os

# Імпортуємо importlib.util для ручного завантаження користувацького модуля
import importlib.util


# Формуємо повний шлях до файлу math.py, який лежить поруч із поточним файлом
module_path = os.path.join(os.path.dirname(__file__), "math.py")

# Створюємо специфікацію для завантаження користувацького модуля
spec = importlib.util.spec_from_file_location("custom_math", module_path)

# Створюємо об'єкт модуля на основі специфікації
custom_math = importlib.util.module_from_spec(spec)

# Виконуємо завантаження коду з файлу math.py у створений модуль
spec.loader.exec_module(custom_math)

# Викликаємо функцію sqrt з користувацького модуля math.py
custom_math.sqrt()

# Викликаємо функцію sqrt зі стандартного модуля math
print(built_in_math.sqrt(16))