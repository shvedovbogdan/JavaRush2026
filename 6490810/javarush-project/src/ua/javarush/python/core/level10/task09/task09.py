# Використання traceback

# Напишіть функцію divide_numbers, яка приймає два аргументи та ділить перше число на друге.
# Якщо виникає виключення ZeroDivisionError, перехопіть його і виведіть стек-трейс,
# використовуючи модуль traceback.

# Напишіть тут ваш код

import traceback


def divide_numbers(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        traceback.print_exc()