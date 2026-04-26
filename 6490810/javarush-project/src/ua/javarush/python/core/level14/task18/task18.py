# Асинхронний генератор

# Напишіть асинхронний генератор, який буде генерувати числа від 0 до 2 із затримкою в 1 секунду між числами.
# Використовуйте цей генератор в асинхронній функції, щоб вивести значення на екран.

# Напишіть тут ваш код

import asyncio


async def number_generator():
    for i in range(3):
        await asyncio.sleep(1)
        yield i


async def main():
    async for number in number_generator():
        print(number)


asyncio.run(main())