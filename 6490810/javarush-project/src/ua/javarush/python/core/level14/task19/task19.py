# Використання багатопроцесорності

# Напишіть програму, яка створює 4 паралельні процеси.
# Кожен процес повинен друкувати своє ім'я та поточний ідентифікатор процесу.
# Використовуйте модуль multiprocessing.

# Напишіть тут ваш код
import multiprocessing
import os


def worker():
    print(f"Process name: {multiprocessing.current_process().name}, PID: {os.getpid()}")


if __name__ == "__main__":
    processes = []

    for _ in range(4):
        process = multiprocessing.Process(target=worker)
        processes.append(process)
        process.start()

    for process in processes:
        process.join()