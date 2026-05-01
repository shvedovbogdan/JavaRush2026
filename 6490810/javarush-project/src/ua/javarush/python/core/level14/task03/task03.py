# Створення та виконання асинхронних функцій
# Creating and running asynchronous functions

# Напишіть програму, яка створює та виконує кілька асинхронних функцій,
# кожна з яких використовує оператор await для очікування завершення іншої асинхронної функції.
#
# Write a program that creates and runs several asynchronous functions,
# each of which uses the await operator to wait for another asynchronous function to finish.

# Імпортуємо модуль asyncio для роботи з асинхронним кодом
# Import the asyncio module for asynchronous programming
import asyncio


# Створюємо першу асинхронну функцію
# Create the first asynchronous function
async def task1():
    # Виводимо повідомлення про початок виконання першої задачі
    # Print a message that the first task has started
    print("Початок task1")
    print("Start of task1")

    # Робимо асинхронну паузу на 1 секунду
    # Make an asynchronous pause for 1 second
    await asyncio.sleep(1)

    # Виводимо повідомлення про завершення першої задачі
    # Print a message that the first task has finished
    print("Завершення task1")
    print("End of task1")


# Створюємо другу асинхронну функцію
# Create the second asynchronous function
async def task2():
    # Виводимо повідомлення про початок другої задачі
    # Print a message that the second task has started
    print("Початок task2")
    print("Start of task2")

    # Очікуємо завершення першої асинхронної функції
    # Wait for the first asynchronous function to finish
    await task1()

    # Виводимо повідомлення про завершення другої задачі
    # Print a message that the second task has finished
    print("Завершення task2")
    print("End of task2")


# Створюємо третю асинхронну функцію
# Create the third asynchronous function
async def task3():
    # Виводимо повідомлення про початок третьої задачі
    # Print a message that the third task has started
    print("Початок task3")
    print("Start of task3")

    # Очікуємо завершення другої асинхронної функції
    # Wait for the second asynchronous function to finish
    await task2()

    # Виводимо повідомлення про завершення третьої задачі
    # Print a message that the third task has finished
    print("Завершення task3")
    print("End of task3")


# Створюємо головну асинхронну функцію
# Create the main asynchronous function
async def main():
    # У головній функції запускаємо третю задачу,
    # яка всередині себе викличе другу, а та — першу
    #
    # In the main function, we run the third task,
    # which will call the second one, and the second will call the first
    await task3()


# Запускаємо головну асинхронну функцію через asyncio.run()
# Run the main asynchronous function via asyncio.run()
asyncio.run(main())