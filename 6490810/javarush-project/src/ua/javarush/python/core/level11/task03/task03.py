# Створення простого пакета

# Створіть пакет під назвою mypackage, що містить два модулі: module1.py і module2.py.
# Кожний модуль повинен містити одну функцію.
# Потім використайте цей пакет у тестовому файлі.

# Напишіть тут ваш код

# Імпортуємо конкретні функції з нашого пакета
from mypackage.module1 import function1
from mypackage.module2 import function2

# Або можна імпортувати модулі повністю:
# from mypackage import module1, module2

# Використовуємо функції
print(function1())
print(function2())