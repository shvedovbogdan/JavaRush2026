# Тривалість роботи.

# Напишіть програму, яка створює декоратор для вимірювання часу виконання функції.
# Програма повинна:
# Визначити декоратор time_decorator, який вимірює та виводить час виконання функції.
# Застосувати декоратор до функції compute_square(n),
# яка обчислює квадрат числа та імітує затримку за допомогою time.sleep().
# Викликати функцію compute_square(n).

# Напишіть тут ваш код

import time


def time_decorator(func):
    def wrapper(n):
        start_time = time.time()
        result = func(n)
        end_time = time.time()
        print(f"Execution time: {end_time - start_time} seconds")
        return result
    return wrapper


@time_decorator
def compute_square(n):
    time.sleep(1)
    print(n ** 2)


compute_square(5)