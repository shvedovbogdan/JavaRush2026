# Метод run()
# run() method

# Напишіть асинхронну програму, яка виводить на екран "Початок", потім робить паузу на 3 секунди,
# виводить "В процесі", знову робить паузу на 2 секунди і виводить "Кінець".
# Використайте метод asyncio.run() для запуску основної корутини.
#
# Write an asynchronous program that prints "Початок", then waits for 3 seconds,
# prints "В процесі", waits again for 2 seconds, and prints "Кінець".
# Use the asyncio.run() method to start the main coroutine.

# Імпортуємо модуль asyncio для роботи з асинхронним кодом
# Import the asyncio module for asynchronous programming
import asyncio


# Створюємо основну асинхронну корутину
# Create the main asynchronous coroutine
async def main():
    # Виводимо початкове повідомлення перед першою паузою
    # Print the starting message before the first delay
    print("Початок")

    # Робимо асинхронну паузу на 3 секунди
    # Make an asynchronous delay for 3 seconds
    await asyncio.sleep(3)

    # Виводимо повідомлення після першої паузи
    # Print the message after the first delay
    print("В процесі")

    # Робимо асинхронну паузу на 2 секунди
    # Make an asynchronous delay for 2 seconds
    await asyncio.sleep(2)

    # Виводимо фінальне повідомлення після другої паузи
    # Print the final message after the second delay
    print("Кінець")


# Запускаємо основну корутину через asyncio.run()
# Run the main coroutine via asyncio.run()
asyncio.run(main())