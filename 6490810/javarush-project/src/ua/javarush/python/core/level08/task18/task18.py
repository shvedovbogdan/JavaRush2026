# Timezone.

# Напишіть програму, яка конвертує поточний час із часового поясу UTC у заданий користувачем часовий пояс.
# Програма повинна:
# Отримати поточний час у часовому поясі UTC.
# Запросити у користувача зміщення в годинах відносно UTC.
# Створити об'єкт часового поясу із заданим зміщенням.
# Конвертувати поточний час у заданий часовий пояс.
# Вивести поточний час у UTC і у заданому часовому поясі.

# Напишіть тут ваш код

from datetime import datetime, timezone, timedelta

utc_time = datetime.now(timezone.utc)
offset = int(input())

user_timezone = timezone(timedelta(hours=offset))
user_time = utc_time.astimezone(user_timezone)

print(utc_time)
print(user_time)