# Фігури.

# Створіть базовий клас Shape, який буде мати метод area для обчислення площі.
# Потім створіть два дочірніх класи Rectangle і Circle, які будуть наслідувати від Shape
# і перевизначати метод area для обчислення площі прямокутника і кола відповідно.

# Підключаємо модуль math для використання числа pi
import math


# Створюємо базовий клас Shape
class Shape:
    # Базовий метод area, який буде перевизначатися в дочірніх класах
    def area(self):
        pass


# Створюємо клас Rectangle, який наслідується від Shape
class Rectangle(Shape):
    # Конструктор приймає ширину та висоту прямокутника
    def __init__(self, width, height):
        self.width = width
        self.height = height

    # Перевизначаємо метод area для обчислення площі прямокутника
    def area(self):
        return self.width * self.height


# Створюємо клас Circle, який також наслідується від Shape
class Circle(Shape):
    # Конструктор приймає радіус кола
    def __init__(self, radius):
        self.radius = radius

    # Перевизначаємо метод area для обчислення площі кола
    def area(self):
        return math.pi * self.radius ** 2


# Створюємо об'єкт прямокутника з шириною 3 і висотою 4
rect = Rectangle(3, 4)
# Виводимо площу прямокутника
print(f"Area of rectangle: {rect.area()}")

# Створюємо об'єкт кола з радіусом 5
circle = Circle(5)
# Виводимо площу кола
print(f"Area of circle: {circle.area()}")