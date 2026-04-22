# Імпорт елементів з модуля

# Створіть модуль geometry.py, який містить функції circle_area(radius) та rectangle_area(length, width).
# Потім імпортуйте тільки функцію circle_area і використовуйте її в іншому файлі.

# Напишіть тут ваш код
# Імпортуємо ТІЛЬКИ circle_area
from geometry import circle_area

# Використовуємо функцію
r = 5
area = circle_area(r)

print(f"Площа кола з радіусом {r}: {area}")

# Спроба викликати rectangle_area(10, 5) тут викличе помилку NameError,
# оскільки ми її не імпортували.