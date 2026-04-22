# Обробка виключень Future

# Напишіть програму, яка створює об'єкт Future і встановлює для нього виключення через 2 секунди.
# Використовуйте метод set_exception для встановлення виключення і обробіть це виключення після його виникнення.

# Напишіть тут ваш код

import asyncio


async def set_future_exception(future):
    await asyncio.sleep(2)
    future.set_exception(Exception("Something went wrong"))


async def main():
    future = asyncio.Future()
    asyncio.create_task(set_future_exception(future))

    try:
        await future
    except Exception as e:
        print(e)


asyncio.run(main())