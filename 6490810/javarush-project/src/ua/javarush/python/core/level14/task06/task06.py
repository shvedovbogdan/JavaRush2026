# Метод sleep()
# sleep() method

# Напишіть асинхронну функцію, яка приймає рядок і затримку в секундах,
# потім виводить рядок після вказаної затримки.
# Створіть дві задачі, кожна з яких викликає цю функцію з різними рядками і затримками.
# Запустіть їх одночасно, використовуючи метод asyncio.run().
#
# Write an asynchronous function that takes a string and a delay in seconds,
# then prints the string after the specified delay.
# Create two tasks, each calling this function with different strings and delays.
# Run them simultaneously using the asyncio.run() method.

# Імпортуємо модуль asyncio для роботи з асинхронним кодом
# Import the asyncio module for asynchronous programming
import asyncio


# Створюємо асинхронну функцію, яка приймає рядок і затримку
# Create an asynchronous function that takes a string and a delay
async def delayed_print(text, delay):
    # Чекаємо вказану кількість секунд без блокування програми
    # Wait for the specified number of seconds without blocking the program
    await asyncio.sleep(delay)

    # Після завершення затримки виводимо переданий рядок
    # After the delay is finished, print the provided string
    print(text)


# Створюємо головну асинхронну функцію
# Create the main asynchronous function
async def main():
    # Створюємо першу асинхронну задачу
    # Create the first asynchronous task
    task1 = asyncio.create_task(delayed_print("Перше повідомлення", 2))

    # Створюємо другу асинхронну задачу
    # Create the second asynchronous task
    task2 = asyncio.create_task(delayed_print("Друге повідомлення", 1))

    # Очікуємо завершення обох задач одночасно
    # Wait for both tasks to finish simultaneously
    await asyncio.gather(task1, task2)


# Запускаємо головну корутину через asyncio.run()
# Run the main coroutine via asyncio.run()
asyncio.run(main())