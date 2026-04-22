# Багаторазовий декоратор.

# Напишіть програму, яка створює декоратор для повторного виклику функції задану кількість разів.
# Програма повинна:
# Визначити декоратор repeat(num_times), який приймає кількість повторів як аргумент.
# Застосувати декоратор до функції say_hello(name), яка виводить привітальне повідомлення.
# Викликати функцію say_hello(name).

# Напишіть тут ваш код

def repeat(num_times):
    def decorator(func):
        def wrapper(name):
            for _ in range(num_times):
                func(name)
        return wrapper
    return decorator


@repeat(3)
def say_hello(name):
    print(f"Hello, {name}!")


say_hello("Alice")