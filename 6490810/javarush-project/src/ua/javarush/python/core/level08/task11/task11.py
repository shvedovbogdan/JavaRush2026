# Множина декораторів.

# Напишіть програму, яка використовує кілька декораторів для однієї функції.
# Програма повинна:
# Визначити два декоратори decorator1 і decorator2, які логують свої виклики.
# Застосувати обидва декоратори до функції say_hello.
# Викликати функцію say_hello.

# Напишіть тут ваш код

def decorator1(func):
    def wrapper():
        print("Decorator 1 called")
        func()
    return wrapper


def decorator2(func):
    def wrapper():
        print("Decorator 2 called")
        func()
    return wrapper


@decorator1
@decorator2
def say_hello():
    print("Hello!")


say_hello()