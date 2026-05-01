# Виконання декількох завдань паралельно
# Running multiple tasks in parallel

# Напишіть програму, яка використовує asyncio.gather() для виконання декількох асинхронних завдань паралельно
# та збирає їх результати.
#
# Write a program that uses asyncio.gather() to run multiple asynchronous tasks in parallel
# and collect their results.

# Імпортуємо модуль asyncio для роботи з асинхронними задачами
# Import the asyncio module for working with asynchronous tasks
import asyncio


# Створюємо першу асинхронну функцію
# Create the first asynchronous function
async def task1():
    # Виводимо повідомлення про початок першої задачі
    # Print a message about starting the first task
    print("Початок task1")
    print("Start of task1")

    # Імітуємо асинхронну роботу затримкою в 2 секунди
    # Simulate asynchronous work with a 2-second delay
    await asyncio.sleep(2)

    # Виводимо повідомлення про завершення першої задачі
    # Print a message about finishing the first task
    print("Завершення task1")
    print("End of task1")

    # Повертаємо результат першої задачі
    # Return the result of the first task
    return "Результат task1"


# Створюємо другу асинхронну функцію
# Create the second asynchronous function
async def task2():
    # Виводимо повідомлення про початок другої задачі
    # Print a message about starting the second task
    print("Початок task2")
    print("Start of task2")

    # Імітуємо асинхронну роботу затримкою в 1 секунду
    # Simulate asynchronous work with a 1-second delay
    await asyncio.sleep(1)

    # Виводимо повідомлення про завершення другої задачі
    # Print a message about finishing the second task
    print("Завершення task2")
    print("End of task2")

    # Повертаємо результат другої задачі
    # Return the result of the second task
    return "Результат task2"


# Створюємо головну асинхронну функцію
# Create the main asynchronous function
async def main():
    # Запускаємо task1 і task2 паралельно за допомогою asyncio.gather()
    # Run task1 and task2 in parallel using asyncio.gather()
    results = await asyncio.gather(task1(), task2())

    # Виводимо список результатів обох задач
    # Print the list of results from both tasks
    print("Результати:", results)
    print("Results:", results)


# Запускаємо головну асинхронну функцію через asyncio.run()
# Run the main asynchronous function via asyncio.run()
asyncio.run(main())