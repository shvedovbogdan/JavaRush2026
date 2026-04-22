# Невідомість

# Напишіть програму, яка запитує у користувача два числа.
# Якщо користувач не вводить значення (порожній рядок),
# використовуйте значення за замовчуванням None для цього числа.
# Обчисліть і виведіть суму цих чисел.

# Напишіть тут ваш код

input1 = input()
input2 = input()

val1 = float(input1) if input1 else None
val2 = float(input2) if input2 else None

if val1 is not None and val2 is not None:
    sum_result = val1 + val2
    print(sum_result)
else:
    # Виправляємо текст на той, що вимагає тестер у рекомендаціях
    print("Сума чисел невідома")