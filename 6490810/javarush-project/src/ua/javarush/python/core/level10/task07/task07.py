# Отримання числа.

# Напишіть функцію process_input, яка приймає рядок і намагається перетворити його в ціле число.
# Якщо перетворення успішне, функція повинна повертати квадрат числа.
# Якщо рядок не є числом, обробіть ValueError і виведіть повідомлення про помилку.
# Якщо рядок порожній, обробіть IndexError і виведіть відповідне повідомлення.

# Напишіть тут ваш код

# Приклади виклику функції
# print(process_input("5"))         # Вивід: 25
# print(process_input("abc"))       # Вивід: Помилка: введений рядок не є числом.
# print(process_input(""))          # Вивід: Помилка: введено порожній рядок.

def process_input(value):
    try:
        if value == "":
            raise IndexError
        number = int(value)
        return number ** 2
    except ValueError:
        return "Помилка: введений рядок не є числом."
    except IndexError:
        return "Помилка: введено порожній рядок."


print(process_input("5"))
print(process_input("abc"))
print(process_input(""))