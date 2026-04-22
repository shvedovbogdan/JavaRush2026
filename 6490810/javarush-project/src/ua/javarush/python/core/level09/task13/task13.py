# Домашні тварини.

# Напишіть функцію check_type для перевірки, чи є переданий об'єкт екземпляром класу Animal або його підкласів.
# Використайте функцію isinstance() для виконання перевірки.
# Потім створіть класи Animal, Dog, Cat і перевірте декілька об'єктів.

# Напишіть тут ваш код

# Створюємо базовий клас Animal
class Animal:
    pass


# Створюємо клас Dog як підклас Animal
class Dog(Animal):
    pass


# Створюємо клас Cat як підклас Animal
class Cat(Animal):
    pass


# Функція перевіряє, чи є об'єкт екземпляром Animal або його підкласів
def check_type(obj):
    return isinstance(obj, Animal)


# Створюємо об'єкт базового класу Animal
animal = Animal()
# Створюємо об'єкт класу Dog
dog = Dog()
# Створюємо об'єкт класу Cat
cat = Cat()

# Перевіряємо об'єкт Animal
print(check_type(animal))
# Перевіряємо об'єкт Dog
print(check_type(dog))
# Перевіряємо об'єкт Cat
print(check_type(cat))