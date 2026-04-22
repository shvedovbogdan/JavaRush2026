# Асинхронне програмування

# Напишіть асинхронну програму, яка виконує 30 задач паралельно.
# Кожна задача має очікувати 2 секунди і потім виводити своє повідомлення "Task n done", де n - номер задачі.
# Використайте модуль asyncio.

# Напишіть тут ваш код

import asyncio


async def task(n):
    await asyncio.sleep(2)
    print(f"Task {n} done")


async def main():
    tasks = []
    for i in range(1, 31):
        tasks.append(asyncio.create_task(task(i)))
    await asyncio.gather(*tasks)


asyncio.run(main())