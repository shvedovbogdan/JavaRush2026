# Витяг інформації з винятку

# Напишіть функцію read_integer, яка приймає рядок і намагається перетворити його на ціле число.
# Якщо виникає ValueError, обробіть виняток та виведіть аргументи помилки і тип помилки.
# Додатково, збережіть виняток у змінній і виведіть її за межами блока except.

# Напишіть тут ваш код

def read_integer(value):
    error = None
    try:
        return int(value)
    except ValueError as e:
        error = e
        print(e.args)
        print(type(e))
    print(error)