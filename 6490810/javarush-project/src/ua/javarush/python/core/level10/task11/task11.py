# Запуск стандартної виключної ситуації

# Напишіть функцію check_positive, яка приймає число і перевіряє, чи є воно додатним.
# Якщо число від'ємне або дорівнює нулю,
# функція повинна викликати виключення ValueError з повідомленням "Number must be positive".

# Напишіть тут ваш код

def check_positive(number):
    if number <= 0:
        raise ValueError("Number must be positive")