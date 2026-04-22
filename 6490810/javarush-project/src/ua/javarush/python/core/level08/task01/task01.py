# Системні функції.

# Напишіть програму, яка створює декілька об'єктів різних типів і
# використовує функції id(), hash(), і dir() для виконання наступних операцій:
# Визначити та вивести унікальні ідентифікатори об'єктів за допомогою id().
# Вивести хеш-значення хешованих об'єктів за допомогою hash().
# Вивести список атрибутів та методів об'єкта за допомогою dir().

# Напишіть тут ваш код

num = 10
text = "Привіт"
items = [1, 2, 3]

print("ID num:", id(num))
print("ID text:", id(text))
print("ID items:", id(items))

print("Hash num:", hash(num))
print("Hash text:", hash(text))

print("dir num:", dir(num))
print("dir text:", dir(text))
print("dir items:", dir(items))