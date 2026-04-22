# Замороження

# Напишіть програму, яка створює декілька об'єктів типу frozenset із різних ітерованих об'єктів (список, рядок).
# Програма повинна:
# Створити frozenset із списку.
# Створити frozenset із рядка.
# Виконати об'єднання, перетин, різницю та симетричну різницю двох frozenset множин.
# Вивести результати кожної операції.

# Напишіть тут ваш код

# 1. Створити frozenset із списку
list_data = [1, 2, 3, 4, 5]
fs1 = frozenset(list_data)

# 2. Створити frozenset із рядка
string_data = "python"
fs2 = frozenset(string_data)

# 3. Операція об'єднання (| або union)
union_res = fs1.union(fs2)
print(f"Об'єднання: {union_res}")

# 4. Операція перетину (& або intersection)
# Оскільки ми використовуємо числа та літери, перетин буде порожнім,
# але операція має бути виконана
intersect_res = fs1.intersection(fs2)
print(f"Перетин: {intersect_res}")

# 5. Операція різниці (- або difference)
diff_res = fs1.difference(fs2)
print(f"Різниця: {diff_res}")

# 6. Операція симетричної різниці (^ або symmetric_difference)
sym_diff_res = fs1.symmetric_difference(fs2)
print(f"Симетрична різниця: {sym_diff_res}")