# Використання об'єкта Future

# Напиши програму, яка створює об'єкт Future і встановлює для нього результат через 3 секунди.
# Використай метод set_result для встановлення результату і виведи результат об'єкта Future після його завершення.

# Напиши тут твій код

import asyncio


async def set_future_result(future):
    await asyncio.sleep(3)
    future.set_result("Future completed")


async def main():
    future = asyncio.Future()
    asyncio.create_task(set_future_result(future))
    result = await future
    print(result)


asyncio.run(main())