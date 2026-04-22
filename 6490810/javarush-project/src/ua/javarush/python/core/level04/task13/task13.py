# Випадкова функція

# Напишіть функцію generate_random_number(),
# яка виводить на екран випадкове число від -200 до 0.

# Напишіть тут ваш код

import random

def generate_random_number():
    # Генеруємо ціле число в діапазоні від -200 до 0 включно
    random_num = random.randint(-200, 0)
    # Виводимо його на екран
    print(random_num)

# Виклик функції для перевірки
generate_random_number()