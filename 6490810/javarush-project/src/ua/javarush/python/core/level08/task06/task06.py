# Замикання.

# Напишіть програму, яка створює функцію фільтра з використанням замикань.
# Програма повинна:
# Визначити зовнішню функцію make_filter(threshold),
# яка створює і повертає внутрішню функцію filter_func(value).
# Внутрішня функція filter_func(value) повинна повертати True, якщо value більше threshold.
# Створити декілька функцій фільтрів з різними пороговими значеннями і
# використовувати їх для фільтрації списку даних, виводячи результат на екран.

# Напишіть тут ваш код

def make_filter(threshold):
    # Внутрішня функція "запам'ятовує" значення threshold
    def filter_func(value):
        return value > threshold

    return filter_func


# Створюємо фільтри з різними порогами
filter_more_than_10 = make_filter(10)
filter_more_than_50 = make_filter(50)

# Тестові дані
data = [5, 12, 45, 60, 8, 100]

# Використовуємо створені функції для фільтрації
# Функція filter() приймає умову та список
result_10 = list(filter(filter_more_than_10, data))
result_50 = list(filter(filter_more_than_50, data))

# Виводимо результати
print(f"Більше 10: {result_10}")
print(f"Більше 50: {result_50}")
