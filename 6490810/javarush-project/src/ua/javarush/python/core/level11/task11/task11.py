# Перевантаження операторів порівняння

# Напишіть клас Person, який буде представляти людину з атрибутами name і age.
# Реалізуйте перевантаження операторів порівняння == і < для порівняння людей за віком.

# Напишіть тут ваш код

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __eq__(self, other):
        return self.age == other.age

    def __lt__(self, other):
        return self.age < other.age