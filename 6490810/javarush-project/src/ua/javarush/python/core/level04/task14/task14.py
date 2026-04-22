# Випадковий аргумент

# Напишіть функцію  print_random(a,b,c), яка виводить на екран випадково вибраний переданий аргумент.

# Напишіть тут ваш код

import random

def print_random(a, b, c):
    # Об'єднуємо аргументи у список
    options = [a, b, c]
    # Вибираємо один випадковий елемент зі списку
    result = random.choice(options)
    # Виводимо його на екран
    print(result)

# Приклад виклику функції
print_random("Python", 42, True)