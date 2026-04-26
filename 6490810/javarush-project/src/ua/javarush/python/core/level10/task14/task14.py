# Ієрархія користувацьких виключень

# Створіть базовий клас виключень ApplicationError і два підкласи NegativeValueError та ValueTooLargeError.
# Реалізуйте функцію check_number, яка буде викликати відповідне виключення,
# якщо число від'ємне або занадто велике.
# Обробіть виключення в блоці try-except.

# Напишіть тут ваш код

class ApplicationError(Exception):
    pass


class NegativeValueError(ApplicationError):
    pass


class ValueTooLargeError(ApplicationError):
    pass


def check_number(number):
    if number < 0:
        raise NegativeValueError("Число від'ємне")
    if number > 100:
        raise ValueTooLargeError("Число занадто велике")


try:
    check_number(-5)
except NegativeValueError as e:
    print(e)
except ValueTooLargeError as e:
    print(e)